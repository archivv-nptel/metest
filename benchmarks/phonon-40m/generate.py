import os, json, pathlib, time, hashlib, subprocess, sys, resource
import numpy as np, soundfile as sf, ptts
D=pathlib.Path(__file__).resolve().parent
os.environ['HF_HOME']=str(D/'phonon-cache')
os.environ['XDG_CACHE_HOME']=str(D/'phonon-cache')
os.environ['RAYON_NUM_THREADS']='4'
cases=json.loads((D/'cases.json').read_text())
manifest=D/'manifest.jsonl'
def record(r):
 with manifest.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps({k:v for k,v in r.items() if k not in ('reference','text','turns')},ensure_ascii=False),flush=True)
done={r['id'] for r in map(json.loads,manifest.read_text().splitlines()) if r.get('status')=='ok'} if manifest.exists() else set()
start=time.perf_counter(); tts=ptts.TTS(str(D/'model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(D.parent/'complex-english'/'voices'),seed=42,temperature=0.3)
print('TTS_LOAD_SECONDS',time.perf_counter()-start,flush=True)
for case in cases:
 ident=case['id']
 if ident in done:continue
 p=D/(ident+'.wav');t=time.perf_counter()
 print('TTS_START',ident,flush=True)
 if 'turns' in case:
  parts=[]
  for i,turn in enumerate(case['turns']):
   part=D/(ident+'-turn'+str(i)+'.wav'); tts.save(str(part),turn['text'],voice=turn['voice'],seed=42+i)
   a,sr=sf.read(part,dtype='float32'); assert sr==24000 and a.ndim==1
   parts.extend([a,np.zeros(2400,dtype=np.float32)])
  sf.write(p,np.concatenate(parts[:-1]),24000,subtype='PCM_16')
  ref=' '.join(x['text'] for x in case['turns'])
 else:
  tts.save(str(p),case['text'],voice=case['voice'],seed=42);ref=case['text']
 info=sf.info(p);assert info.duration>1 and info.samplerate==24000 and info.channels==1
 record({**case,'reference':ref,'status':'ok','audio':p.name,'seconds':info.duration,'tts_seconds':time.perf_counter()-t,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sample_rate':info.samplerate,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
# Retime and telephone-filter original TTS speech, no extra music or sound generation.
rows={x['id']:x for x in map(json.loads,manifest.read_text().splitlines()) if x.get('status')=='ok'}
variants=[('08-fast-technical','03-technical-explanation','atempo=1.45','Same explanation at 1.45x speech speed',24000),('09-telephone-numbers','05-numbers-structured','highpass=f=300,lowpass=f=3400','Telephone-band speech, 8 kHz',8000)]
for ident,src,filter,cat,sr in variants:
 if ident in done:continue
 p=D/(ident+'.wav');x=rows[src]
 subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(D/x['audio']),'-af',filter,'-ar',str(sr),'-ac','1',str(p)],check=True)
 record({'id':ident,'category':cat,'status':'ok','source':src,'reference':x['reference'],'audio':p.name,'seconds':sf.info(p).duration,'tts_seconds':None,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sample_rate':sr})
print('TTS_COMPLETE',flush=True)
