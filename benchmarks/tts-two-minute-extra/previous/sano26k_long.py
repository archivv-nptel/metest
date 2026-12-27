import pathlib,sys,os,re,json,time,hashlib
import numpy as np,soundfile as sf
D=pathlib.Path(__file__).resolve().parent;ROOT=pathlib.Path('/tmp/compact-tts');sys.path.insert(0,str(ROOT/'pkgs'));os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',RAYON_NUM_THREADS='4',XDG_CACHE_HOME=str(ROOT/'cache'));import sanotts
c=next(x for x in json.loads((D.parent/'cases.json').read_text()) if x['id']=='10-long-horror-explainer');text=c['text'];t=time.perf_counter();obj=sanotts.Synthesizer(voice_dir=ROOT/'cache/sano/en-hfc-26k');load=time.perf_counter()-t
assert 'onnxruntime' not in sys.modules, 'Unexpected ONNX runtime import'
def piece(s):
 try:r=obj.synthesize(s);return [r.audio],r.sample_rate
 except Exception as e:
  w=s.split()
  if len(w)<=1 or not ('maximum' in str(e) or 'too long' in str(e)):raise
  k=len(w)//2;a,sr=piece(' '.join(w[:k]));b,s2=piece(' '.join(w[k:]));assert sr==s2;return a+b,sr
st=time.perf_counter();a=[]
for q in re.split(r'(?<=[.!?।。！？])\s+|(?<=[。！？])',text.strip()):
 if q.strip():v,sr=piece(q);a.extend(v)
x=np.concatenate([v for i,q in enumerate(a) for v in ([q,np.zeros(int(.10*sr),np.float32)] if i+1<len(a) else [q])]);elapsed=time.perf_counter()-st;assert sr==24000 and np.isfinite(x).all();f=D/'sano-26k-long-story.wav';sf.write(f,x,sr,subtype='PCM_16');res={'name':'sano-26k','audio_s':len(x)/sr,'tts_s':elapsed,'load_s':load,'parts':len(a),'ref':text,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'file':str(f)};(D/'sano-26k-long.json').write_text(json.dumps(res,indent=2));print(json.dumps({k:v for k,v in res.items() if k!='ref'}))
