import os,sys,json,time,math,pathlib,subprocess,resource,re,unicodedata
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',HF_HUB_DISABLE_TELEMETRY='1',RAYON_NUM_THREADS='4',OMP_NUM_THREADS='6')
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;ROOT=D.parent;A=ROOT/'asr-benchmark';S=ROOT/'s2s-studio';M=S/'multilingual/models';O=D/'audio';O.mkdir(exist_ok=True)
P=D/'records.jsonl';CASES=json.loads((D/'cases.json').read_text());CODE={'en':'eng','hi':'hin','bn':'ben'}
def records():
 return {r['id']:r for r in map(json.loads,P.read_text().splitlines()) if r.get('id')} if P.exists() else {}
def emit(r):
 r.update(peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 with P.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(r,ensure_ascii=False),flush=True)
 return r
def base(c,i):return c['id']+'-'+str(i+1)
def pcm(path,sr=16000):
 a,s=sf.read(path,dtype='float32');assert a.ndim==1;g=math.gcd(s,sr);return resample_poly(a,sr//g,s//g).astype(np.float32) if s!=sr else a
def save(id,a,sr):
 a=np.asarray(a,dtype=np.float32).reshape(-1);assert len(a)>sr*.1 and np.isfinite(a).all() and np.max(np.abs(a))>1e-4
 name=id+'.wav';sf.write(O/name,a,sr,subtype='PCM_16');return dict(audio=name,audio_seconds=len(a)/sr,sample_rate=sr)
def setup_torch(threads=6):
 import torch
 torch.set_num_threads(threads)
 try:torch.set_num_interop_threads(1)
 except RuntimeError:pass
 torch.manual_seed(42)
 return torch
def tts(lang,role):
 if lang in ('en','hi'):
  import ptts
  path=A/'phonon40/model' if lang=='en' else M/'phonon-hi'
  kw=dict(lang=lang,device='cpu',quant='q8_0',seed=42,temperature=.3)
  if lang=='en':kw['voice_catalog']=str(A/'complex-english/voices')
  t=ptts.TTS(str(path),**kw)
  def go(txt):
   start=time.perf_counter();first=None;parts=[]
   with t.stream(txt,**({'voice':'Easton' if role=='source' else 'Maeve'} if lang=='en' else {})) as stream:
    for b in stream:
     b=np.array(b,dtype=np.float32,copy=True)
     if len(b):first=first or time.perf_counter()-start;parts.append(b)
   return np.concatenate(parts),t.sample_rate,first,time.perf_counter()-start
  return go,'Phonon40M-'+lang+('-Easton' if role=='source' else '-Maeve') if lang=='en' else 'Phonon40M-hi'
 torch=setup_torch();from transformers import AutoTokenizer,VitsModel
 tok=AutoTokenizer.from_pretrained(M/'mms-ben',local_files_only=True);m=VitsModel.from_pretrained(M/'mms-ben',local_files_only=True).eval()
 def go(txt):
  t=time.perf_counter()
  with torch.inference_mode():torch.manual_seed(42);a=m(**tok(txt,return_tensors='pt')).waveform[0].float().numpy()
  return a,m.config.sampling_rate,None,time.perf_counter()-t
 return go,'MMS-TTS-ben'
def source():
 for c in CASES:
  run,name=tts(c['source'],'source')
  for i,t in enumerate(c['turns']):
   id=base(c,i)+'-source'
   if id in records():continue
   a,sr,first,sec=run(t['text']);emit(dict(id=id,stage='source',lang=c['source'],text=t['text'],reference_en=t['reference_en'],model=name,seconds=sec,first_pcm=first,**save(id,a,sr)))
def translate(phase):
 torch=setup_torch();from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
 st=time.perf_counter();path='/tmp/seamless-bf16';p=SeamlessM4TProcessor.from_pretrained(path,local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained(path,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval()
 print('SEAMLESS_LOAD',time.perf_counter()-st,flush=True)
 def work(id,source,target,method='S2ST'):
  old=records()
  if id in old:return old[id]
  src=old[source];st=time.perf_counter()
  if method=='S2ST':
   a=pcm(O/src['audio']);z=p(audio=a,sampling_rate=16000,return_tensors='pt').to(m.device,dtype=m.dtype)
  else:
   txt=old.get(source+'-asr',src)['text'];z=p(text=txt,src_lang=CODE[src['lang']],return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**z,tgt_lang=CODE[target],text_num_beams=1,text_do_sample=False,text_max_new_tokens=160,speech_do_sample=False,return_intermediate_token_ids=True)
  txt=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  eos=bool(y.sequences[0,-1].item()==m.generation_config.eos_token_id)
  return emit(dict(id=id,stage=phase,source_id=source,source_lang=src['lang'],lang=target,text=txt,method=method,model='SeamlessM4T-v2-Large-BF16',seconds=time.perf_counter()-st,eos=eos,**save(id,wav,16000)))
 if phase=='repair':
  def wrong(r):
   if r['lang']=='hi':return not any('\u0900'<=ch<='\u097f' for ch in r['text'])
   if r['lang']=='bn':return not any('\u0980'<=ch<='\u09ff' for ch in r['text'])
   return False
  for c in CASES:
   for i,t in enumerate(c['turns']):
    b=base(c,i);d=records()
    for key in ([b+'-reply-hi'] if c['source']=='en' else [b+'-reply-bn'] if c['source']=='bn' else [b+'-reply-bn',b+'-reply-hi',b+'-pivot-bn']):
     if key not in d or not wrong(d[key]):continue
     src=b+'-relay' if key.endswith('pivot-bn') else b+'-reply-en'
     work(key+'-fallback',src,d[key]['lang'],'T2ST')
  return
 if phase=='pivot':
  c=CASES[2]
  for i,t in enumerate(c['turns']):
   b=base(c,i);work(b+'-pivot-bn',b+'-relay','bn')
  return
 for c in CASES:
  for i,t in enumerate(c['turns']):
   b=base(c,i)
   if phase=='incoming':
    work(b+'-direct',b+'-source',c['target'])
    if c['source']=='hi' and c['target']=='bn':work(b+'-relay',b+'-source','en')
   else:
    # English response to Hindi or Bengali; for Bengali-English, return to Bengali.
    dest=c['source'] if c['target']=='en' else c['target']
    work(b+'-reply-'+dest,b+'-reply-en',dest)
    # In Hindi-Bengali, return the direct Bengali response to Hindi as a round-trip.
    if c['source']=='hi' and dest=='bn':work(b+'-reply-hi',b+'-reply-bn','hi')
def asr_engine(model):
 torch=setup_torch(6)
 from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq,AutoModelForCTC
 path=A/'nano-model' if model=='nano' else M/'omni-ctc-300m'
 p=AutoProcessor.from_pretrained(path,local_files_only=True)
 m=(AutoModelForSpeechSeq2Seq if model=='nano' else AutoModelForCTC).from_pretrained(path,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
 def go(a):
  st=time.perf_counter()
  with torch.inference_mode():
   if model=='nano':
    z=p.apply_transcription_request(a,language='en',transcript_mode='verbatim').to(m.device,dtype=m.dtype);y=m.generate(**z,num_beams=1,max_new_tokens=160);txt=p.decode(y,skip_special_tokens=True,audio_chunk_index=z['audio_chunk_index'])[0]
   else:
    z=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);txt=p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0]
  return txt,time.perf_counter()-st
 return go
def readback(model,phase):
 go=asr_engine(model);rows=records()
 for src,r in rows.items():
  if 'audio' not in r:continue
  if (model=='nano')!=(r['lang']=='en'):continue
  if src+'-asr' in rows:continue
  if phase=='initial' and r['stage'] not in ('source','incoming'):continue
  hyp,sec=go(pcm(O/r['audio']));emit(dict(id=src+'-asr',stage='readback',source_id=src,lang=r['lang'],reference=r['text'],text=hyp,model='Cohere Nano BF16' if model=='nano' else 'OmniASR CTC 300M BF16',seconds=sec))
def llm():
 import httpx
 runtime=S/'v2/runtime/llama-b13712';model=S/'v2/models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf'
 with (D/'server.log').open('w') as log:
  q=subprocess.Popen([str(runtime/'llama-server'),'--offline','--no-webui','--no-ui-mcp-proxy','-m',str(model),'--host','127.0.0.1','--port','8091','-c','4096','-t','4','-tb','4','-np','1','--jinja'],stdout=log,stderr=log)
  c=httpx.Client(trust_env=False,timeout=120)
  try:
   for _ in range(120):
    if q.poll() is not None:raise RuntimeError('server exited')
    try:
     if c.get('http://127.0.0.1:8091/health',timeout=1).status_code==200:break
    except httpx.HTTPError:pass
    time.sleep(.5)
   else:raise RuntimeError('server not ready')
   for case in CASES:
    for mode in (['relay','native'] if case['source']!='en' else ['relay']):
     hist=[]
     for i,t in enumerate(case['turns']):
      b=base(case,i);rows=records()
      if mode=='native':input_id=b+'-source-asr';lang=case['source'];prompt=case['system']+' Respond in '+('Hindi using Devanagari, not English.' if lang=='hi' else 'Bengali script, not English.')
      else:
       input_id=b+('-source-asr' if case['source']=='en' else '-direct-asr' if case['target']=='en' else '-relay-asr');lang='en';prompt=case['system']
      user=rows[input_id]['text'];id=b+'-llm-'+mode
      if id in rows:reply=rows[id]['text']
      else:
       st=time.perf_counter();payload=dict(model='local',messages=[{'role':'system','content':prompt},*hist,{'role':'user','content':user}],temperature=0.0,max_tokens=100,top_k=20,chat_template_kwargs={'enable_thinking':False});resp=c.post('http://127.0.0.1:8091/v1/chat/completions',json=payload);resp.raise_for_status();z=resp.json()
       raw=z['choices'][0]['message'].get('content') or '';reply=' '.join(re.sub(r'<think>.*?</think>','',raw,flags=re.S).replace('*','').split());assert reply,repr(z)
       emit(dict(id=id,stage='llm',model='Mythos-WSP-Qwen3.5-0.8B Q4_K_M',mode=mode,lang=lang,source_id=input_id,input_text=user,history=list(hist),text=reply,raw=raw,seconds=time.perf_counter()-st,finish=z['choices'][0]['finish_reason'],usage=z.get('usage')))
      hist.extend([{'role':'user','content':user},{'role':'assistant','content':reply}])
  finally:q.terminate();q.wait(timeout=20);c.close()
def speak_replies():
 from importlib import import_module
 sys.path.insert(0,str(S/'v2/app'));from s2s_studio.text_normalizer import normalize
 run,name=tts('en','reply')
 for c in CASES:
  for i,t in enumerate(c['turns']):
   b=base(c,i);rows=records();id=b+'-reply-en'
   if id in rows:continue
   r=rows[b+'-llm-relay'];txt=normalize(r['text'])
   # Explicitly speak simple decimal and time formats; retain raw LLM text in record.
   txt=re.sub(r'\b(\d{1,2}):(\d{2})\b',lambda m:m[1]+' '+('o clock' if m[2]=='00' else m[2]),txt)
   if r['finish']=='length':
    n=max(txt.rfind('.'),txt.rfind('!'),txt.rfind('?'))
    if n>15:txt=txt[:n+1]
   a,sr,first,sec=run(txt);emit(dict(id=id,stage='reply-tts',source_id=r['id'],lang='en',text=txt,raw=r['text'],model=name,seconds=sec,first_pcm=first,**save(id,a,sr)))
if __name__=='__main__':
 phase=sys.argv[1]
 if phase=='source':source()
 elif phase in ('incoming','outgoing','pivot','repair'):translate(phase)
 elif phase=='asr':readback(sys.argv[2],sys.argv[3])
 elif phase=='llm':llm()
 else:speak_replies()
