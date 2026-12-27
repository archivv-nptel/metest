import os,sys,time,json,re,subprocess,pathlib,math,unicodedata
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',RAYON_NUM_THREADS='3',OMP_NUM_THREADS='4')
import numpy as np,soundfile as sf,torch,ptts,httpx
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
D=pathlib.Path(__file__).resolve().parent;R=D.parent;A=R/'asr-benchmark';S=R/'s2s-studio';O=D/'audio';O.mkdir(exist_ok=True);L=D/'lesson-turns.jsonl'
sys.path.insert(0,str(S/'v2/app'));from s2s_studio.text_normalizer import normalize
torch.set_num_threads(4);torch.set_num_interop_threads(1)
def log(x):
 with L.open('a') as f:f.write(json.dumps(x,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(x,ensure_ascii=False),flush=True)
def prev():
 return {r['id']:r for r in map(json.loads,L.read_text().splitlines()) if r.get('id')} if L.exists() else {}
def load():
 global p,m,tts
 t=time.perf_counter();p=AutoProcessor.from_pretrained(A/'nano-model',local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(A/'nano-model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();tts=ptts.TTS(str(A/'phonon40/model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(A/'complex-english/voices'),seed=42,temperature=.3);print('LOAD',time.perf_counter()-t,flush=True)
def asr(a,sr,lang='en'):
 t=time.perf_counter(); a=resample_poly(a,16000//math.gcd(sr,16000),sr//math.gcd(sr,16000)).astype(np.float32) if sr!=16000 else a
 with torch.inference_mode():
  z=p.apply_transcription_request(a,language=lang,transcript_mode='verbatim').to(m.device,dtype=m.dtype);y=m.generate(**z,num_beams=1,max_new_tokens=256)
  s=p.decode(y,skip_special_tokens=True,audio_chunk_index=z['audio_chunk_index'])[0]
 return s,time.perf_counter()-t
def speak(ident,role,txt,extra={}):
 old=prev().get(ident)
 if old and (O/old['audio']).exists():return old
 text=normalize(txt);v='Maeve' if role=='Teacher' else 'Easton';t=time.perf_counter()
 path=O/(ident+'.wav');tts.save(str(path),text,voice=v,seed=42)
 sec=time.perf_counter()-t;a,sr=sf.read(path,dtype='float32');assert a.ndim==1 and sr==24000 and len(a)>1200 and np.isfinite(a).all()
 hyp,asec=asr(a,sr)
 r=dict(id=ident,role=role,voice=v,text=txt,spoken=text,transcript=hyp,audio=path.name,audio_seconds=len(a)/sr,tts_seconds=sec,stt_seconds=asec,**extra);log(r);return r
def server():
 runtime=S/'v2/runtime/llama-b13712';model=S/'v2/models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf'
 f=(D/'mythos-server.log').open('w');q=subprocess.Popen([str(runtime/'llama-server'),'--offline','--no-webui','--no-ui-mcp-proxy','-m',str(model),'--host','127.0.0.1','--port','8091','-c','4096','-t','4','-tb','4','-np','1','--jinja'],stdout=f,stderr=f)
 c=httpx.Client(trust_env=False,timeout=120)
 for _ in range(120):
  if q.poll() is not None:raise RuntimeError('server exit')
  try:
   if c.get('http://127.0.0.1:8091/health',timeout=1).status_code==200:return q,c
  except httpx.HTTPError:pass
  time.sleep(.5)
 raise RuntimeError('server startup')
def generate(c,system,user):
 t=time.perf_counter();r=c.post('http://127.0.0.1:8091/v1/chat/completions',json=dict(model='local',messages=[{'role':'system','content':system},{'role':'user','content':user}],temperature=0.0,max_tokens=115,top_k=20,chat_template_kwargs={'enable_thinking':False}));r.raise_for_status()
 z=r.json();raw=z['choices'][0]['message'].get('content') or '';text=re.sub(r'<think>.*?</think>','',raw,flags=re.S);text=re.sub(r'^(Student|Candidate|Answer):\s*','',text.strip(),flags=re.I);text=' '.join(text.replace('*','').split())
 assert text,repr(z)
 return text,dict(llm_raw=raw,llm_seconds=time.perf_counter()-t,llm_usage=z.get('usage'),llm_finish=z['choices'][0]['finish_reason'],llm_input=user)
def main():
 load();q,c=server()
 try:
  speak('lesson-00-intro','Teacher',"Good morning! Today we'll practise English while exploring different subjects. Take your time, explain your reasoning and don't worry about making a mistake. I'll help you check each answer and learn from it.")
  for i,(subject,question,key,hint) in enumerate(json.loads((D/'lesson.json').read_text()),1):
   base=f'lesson-{i:02d}';qr=speak(base+'a-question','Teacher',question,{'subject':subject,'answer_key':key})
   old=prev().get(base+'b-answer')
   if not old:
    text,meta=generate(c,'Roleplay an adult male student practising spoken English with a female teacher. You are a learner, not the teacher. Answer the question in roughly 30 to 45 words in natural conversational English, using your own reasoning. Do not add a question or label. Be honest about uncertainty. Your background: '+hint+'.',qr['transcript'])
    speak(base+'b-answer','Student',text,dict(subject=subject,**meta))
  print('QUESTIONS AND ANSWERS COMPLETE',flush=True)
 finally:q.terminate();q.wait(timeout=20);c.close()
if __name__=='__main__':main()
