import os,sys,time,json,resource,threading,subprocess,pathlib,unicodedata,math,gc
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',RAYON_NUM_THREADS='4',OMP_NUM_THREADS='6')
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
D=pathlib.Path(__file__).resolve().parent;ROOT=D.parent;A=ROOT/'asr-benchmark';S=ROOT/'s2s-studio';M=S/'multilingual/models';OUT=D/'audio'
sys.path.insert(0,str(S/'v2/app'))
CASES=json.loads((D/'cases.json').read_text()); rows=[(c, i+1,txt) for c in CASES for i,txt in enumerate(c['turns'])]
def records(phase): 
 p=D/(phase+'.jsonl')
 return [json.loads(s) for s in p.read_text().splitlines()] if p.exists() else []
def emit(phase,**r):
 r.update(peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 with (D/(phase+'.jsonl')).open('a',encoding='utf8') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(phase,json.dumps(r,ensure_ascii=False),flush=True)
def key(c,i):return c['id']+'-t'+str(i)
def pcm(p,sr=16000):
 a,s=sf.read(p,dtype='float32');a=a.mean(axis=1) if a.ndim==2 else a;g=math.gcd(s,sr);return resample_poly(a,sr//g,s//g) if s!=sr else a
def save(name,a,sr):
 assert len(a)>0 and np.isfinite(a).all()
 p=OUT/(name+'.wav');sf.write(p,a,sr,subtype='PCM_16')
 return dict(audio=p.name,audio_seconds=len(a)/sr,sample_rate=sr,rms=float(np.sqrt(np.mean(a*a))),clipping=float((np.abs(a)>=.999).mean()))
def setup_torch():
 import torch
 torch.set_num_threads(6)
 try:torch.set_num_interop_threads(1)
 except RuntimeError:pass
 return torch
def tts_load(model):
 if model.startswith('phonon'):
  import ptts
  lang='hi' if model.endswith('hi') else 'en';p=M/'phonon-hi' if lang=='hi' else A/('phonon40/model' if model=='phonon40' else 'complex-english/phonon-model')
  kw=dict(lang=lang,device='cpu',quant='q8_0',seed=42,temperature=.3)
  if lang=='en':kw['voice_catalog']=str(A/'complex-english/voices')
  mod=ptts.TTS(str(p),**kw)
  def run(txt):
   t=time.perf_counter(); first=None;parts=[]
   with mod.stream(txt,**({'voice':'Easton'} if lang=='en' else {})) as stream:
    for b in stream:
     b=np.array(b,dtype=np.float32,copy=True)
     if len(b):first=first or time.perf_counter()-t;parts.append(b)
   return np.concatenate(parts),mod.sample_rate,first,time.perf_counter()-t
  return run
 if model=='flite':
  def run(txt):
   t=time.perf_counter();p=D/'flite-temporary.txt';p.write_text(txt)
   z=subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',f'flite=textfile={p}:voice=slt','-f','f32le','-ac','1','-ar','16000','pipe:1'],capture_output=True,check=True);return np.frombuffer(z.stdout,dtype='<f4'),16000,None,time.perf_counter()-t
  return run
 if model.startswith('mms'):
  torch=setup_torch();from transformers import AutoTokenizer,VitsModel
  p=M/model;tok=AutoTokenizer.from_pretrained(p,local_files_only=True);mod=VitsModel.from_pretrained(p,local_files_only=True).eval()
  def run(txt):
   t=time.perf_counter()
   with torch.inference_mode():
    torch.manual_seed(42);a=mod(**tok(txt,return_tensors='pt')).waveform[0].float().numpy()
   duration=time.perf_counter()-t
   return a,mod.config.sampling_rate,duration,duration
  return run
 raise ValueError(model)
TTS_LANG={'phonon31':'en','phonon40':'en','phonon40hi':'hi','mms-hin':'hi','mms-ben':'bn','mms-spa':'es','mms-fra':'fr','flite':'en'}
PRIMARY={'en':'phonon40','hi':'phonon40hi','bn':'mms-ben','es':'mms-spa','fr':'mms-fra'}
def synth(model,phase='tts'):
 t=time.perf_counter();run=tts_load(model);emit(phase,stage='load',model=model,seconds=time.perf_counter()-t)
 if phase=='tts':
  items=[(key(c,i),c['lang'],txt) for c,i,txt in rows if TTS_LANG[model]==c['lang']]
 else:
  items=[(r['id']+'-'+r['model']+'-'+r.get('mode','actual'),r['lang'],r['reply']) for r in records('llm') if r.get('status')=='ok' and r.get('mode')=='actual' and r.get('lang')==TTS_LANG[model] and PRIMARY[r['lang']]==model]
  if model=='phonon40':
   items += [(r['id']+'-'+r['model']+'-relay', 'en',r['reply']) for r in records('relay-llm') if r.get('status')=='ok']
 done={(r.get('model'),r.get('id')) for r in records(phase) if r.get('status')=='ok'}
 for ident,lang,txt in items:
  if (model,ident) in done:continue
  try:
   text=' '.join(''.join(ch for ch in txt if unicodedata.category(ch)!='So' and ch not in '*#`<>[]{}').split())
   if phase=='tts': text=txt
   a,sr,first,sec=run(text);emit(phase,model=model,id=ident,lang=lang,reference=txt,spoken=text,status='ok',seconds=sec,first_pcm_seconds=first,**save(phase+'-'+model+'-'+ident,a,sr))
  except Exception as ex:emit(phase,model=model,id=ident,lang=lang,reference=txt,status='error',error=repr(ex))
def inputs():
 d={r['id']:r for r in records('tts') if r.get('status')=='ok' and PRIMARY.get(r.get('lang'))==r['model']}
 for c,i,txt in rows:
  ident=key(c,i);r=d[ident];a=pcm(OUT/r['audio'])
  if c['id']=='05-noisy-call':
   rng=np.random.default_rng(42);sos=butter(6,[300,3400],btype='bandpass',fs=16000,output='sos');clean=sosfilt(sos,a);noise=sosfilt(sos,rng.normal(size=len(a)));noise*=np.sqrt(np.mean(clean**2)/np.mean(noise**2))/10**(5/20);a=clean+noise
   if np.max(np.abs(a))>.95:a*=.95/np.max(np.abs(a))
  emit('inputs',id=ident,lang=c['lang'],reference=txt,source_tts=r['model'],target=c['target'],status='ok',condition='telephone 300-3400Hz + seeded noise 5 dB SNR' if c['id']=='05-noisy-call' else 'clean',**save('input-'+ident,a,16000))
def norm(s,lang):
 s=''.join(' ' if unicodedata.category(ch)[0] in 'PS' else ch for ch in unicodedata.normalize('NFKC',s).casefold());s=' '.join(s.split())
 return list(s.replace(' ','')) if lang in ('hi','bn','zh') else s.split()
def ed(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
def asr(model):
 torch=setup_torch();t=time.perf_counter()
 if model in ('nano','2b'):
  from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
  p=A/('nano-model' if model=='nano' else 'model');proc=AutoProcessor.from_pretrained(p,local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(p,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
  def run(a,lang):
   mode='auto' if lang in ('hi','bn') else lang
   kw={'language':None if mode=='auto' else lang}
   with torch.inference_mode():
    z=proc.apply_transcription_request(a,transcript_mode='clean',**kw).to(m.device,dtype=m.dtype);y=m.generate(**z,num_beams=1,max_new_tokens=160)
    return proc.decode(y,skip_special_tokens=True,audio_chunk_index=z['audio_chunk_index'])[0],mode
 elif model=='omni':
  from transformers import AutoProcessor,AutoModelForCTC
  p=M/'omni-ctc-300m';proc=AutoProcessor.from_pretrained(p,local_files_only=True);m=AutoModelForCTC.from_pretrained(p,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
  def run(a,lang):
   with torch.inference_mode():
    z=proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);return proc.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0],'auto'
 else:
  from faster_whisper import WhisperModel
  m=WhisperModel(str(M/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=6,local_files_only=True)
  def run(a,lang):
   s,info=m.transcribe(a,language=lang,beam_size=1,condition_on_previous_text=False,max_new_tokens=96);return ' '.join(x.text for x in s),lang
 emit('asr',stage='load',model=model,seconds=time.perf_counter()-t)
 done={(r.get('model'),r.get('audio')) for r in records('asr') if r.get('status')=='ok'}
 # Each STT sees same eleven primary recordings. Nano/Omni additionally score alternate TTS voices.
 items=[dict(**r,kind='primary') for r in records('inputs') if r.get('status')=='ok']
 if model in ('nano','omni'):
  items += [dict(**r,kind='tts-control') for r in records('tts') if r.get('status')=='ok' and r['model']!=PRIMARY.get(r['lang']) and ((model=='nano' and r['lang'] in ('en','es','fr')) or (model=='omni' and r['lang'] in ('hi','bn','zh')))]
 for r in items:
  if (model,r['audio']) in done:continue
  t=time.perf_counter()
  try:
   hyp,mode=run(pcm(OUT/r['audio']),r['lang']);sec=time.perf_counter()-t;a,b=norm(r['reference'],r['lang']),norm(hyp,r['lang']);e=ed(a,b)
   emit('asr',model=model,id=r['id'],lang=r['lang'],kind=r['kind'],audio=r['audio'],reference=r['reference'],transcript=hyp,mode=mode,metric='CER' if r['lang'] in ('hi','bn','zh') else 'WER',edits=e,reference_units=len(a),error_rate=e/max(1,len(a)),seconds=sec,audio_seconds=r['audio_seconds'],status='ok')
  except Exception as ex:emit('asr',model=model,id=r['id'],lang=r['lang'],audio=r['audio'],kind=r['kind'],status='error',error=repr(ex),seconds=time.perf_counter()-t)
if __name__=='__main__':
 op=sys.argv[1]
 if op=='tts':synth(sys.argv[2])
 elif op=='reply-tts':synth(sys.argv[2],'reply-tts')
 elif op=='inputs':inputs()
 elif op=='asr':asr(sys.argv[2])
