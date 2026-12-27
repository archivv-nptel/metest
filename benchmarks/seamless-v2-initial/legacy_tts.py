import os,time,json,threading,pathlib,sys,hashlib,resource
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',RAYON_NUM_THREADS='4')
import soundfile as sf,numpy as np,torch
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';R=D.parent
torch.set_num_threads(6);torch.set_num_interop_threads(1)
sys.path.insert(0,str(R/'s2s-studio/v2/app'))
from s2s_studio.language_router import REGISTRY,LanguageTTS
rows=[r for r in map(json.loads,(E/'translation.jsonl').read_text().splitlines()) if r.get('kind')=='llm-reply' and r.get('chunk')=='mythos' and r.get('status')=='ok']
out=[]
for r in rows:
 code='hi' if r['lang']=='hin' else 'bn';m=R/'s2s-studio/multilingual/models'/('phonon-hi' if code=='hi' else 'mms-ben')
 begin=time.perf_counter();tts=LanguageTTS(m,REGISTRY[code]);load=time.perf_counter()-begin
 text=r['translation_text'];parts=[];first=None;t=time.perf_counter()
 for block in tts.stream(text,None,threading.Event()):
  if len(block):
   first=first or time.perf_counter();parts.append(block)
 assert parts;pcm=np.concatenate(parts);assert np.isfinite(pcm).all();a=resample_poly(pcm,2,3)
 fn=f'legacy-tts-{r["lang"]}-mythos.wav';sf.write(E/fn,a,16000,subtype='PCM_16')
 o=dict(kind='legacy-tts',lang=r['lang'],chunk='mythos',status='ok',source_reference=text,translation_text=text,audio=fn,sample_rate=16000,audio_seconds=len(a)/16000,inference_seconds=time.perf_counter()-t,first_audio_seconds=first-t,load_seconds=load,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,sha256=hashlib.sha256((E/fn).read_bytes()).hexdigest(),tts_backend=REGISTRY[code].tts_backend)
 out.append(o);print(json.dumps(o,ensure_ascii=False),flush=True)
 del tts
with (E/'translation.jsonl').open('a',encoding='utf8') as f:
 for r in out:f.write(json.dumps(r,ensure_ascii=False)+'\n')
