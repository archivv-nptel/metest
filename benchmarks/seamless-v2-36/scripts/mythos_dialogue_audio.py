import json,pathlib,re,time,os,hashlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',RAYON_NUM_THREADS='3')
import ptts,soundfile as sf,numpy as np
D=pathlib.Path(__file__).parent;R=D.parent;O=D/'results'/'mythos-audio';O.mkdir(exist_ok=True);rows=[x for x in map(json.loads,(D/'results'/'mythos.jsonl').read_text().splitlines()) if 31<=x['id']<=36]
m=ptts.TTS(str(R/'asr-benchmark/phonon40/model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(R/'asr-benchmark/complex-english/voices'),seed=42,temperature=.3)
parts=[];meta=[]
for r in rows:
 for role,voice,text in [('user','Easton',r['input'][-1]['content']),('assistant','Zoey',r['output'])]:
  spoken=' '.join(re.sub(r'[*#`]+','',text).split()).replace('3 × 10⁻⁶','three times ten to the power of minus six');filename=f'{r["id"]}-{role}.wav';t=time.perf_counter();m.save(str(O/filename),spoken,voice=voice,seed=42+r['id']);elapsed=time.perf_counter()-t;a,sr=sf.read(O/filename,dtype='float32');assert sr==24000 and np.isfinite(a).all();parts.extend([a,np.zeros(6000,np.float32)]);meta.append(dict(id=r['id'],role=role,raw_text=text,spoken_text=spoken,audio=filename,seconds=len(a)/sr,synthesis_seconds=elapsed,sha256=hashlib.sha256((O/filename).read_bytes()).hexdigest()));print(meta[-1],flush=True)
x=np.concatenate(parts[:-1]);sf.write(O/'Mythos-actual-six-turn-memory-dialogue.wav',x,24000,subtype='PCM_16');(O/'manifest.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print('COMBINED',len(x)/24000,flush=True)
