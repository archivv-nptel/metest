import os,sys,time,json,pathlib,hashlib,re,resource
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',CUDA_VISIBLE_DEVICES='',LIBRA_COMPILE='0');D=pathlib.Path(__file__).resolve().parent;R=pathlib.Path('/tmp/compact-tts');sys.path.insert(0,str(R/'src/Libra-TTS-main'));import numpy as np,soundfile as sf,torch
# Exact published native Torch CPU backend, with previously validated FP16->FP32 codec promotion. No ONNX execution.
from libra_tts import LibraTTS
torch.set_num_threads(1);torch.set_num_interop_threads(1);t=time.perf_counter();obj=LibraTTS(model=str(R/'models/Libra-TTS'),backend='cuda',batch_size=8,compile=False);assert obj.backend.device.type=='cpu' and 'onnxruntime' not in sys.modules
def promote(x):
 if isinstance(x,dict):
  y={k:promote(v) for k,v in x.items()};w=x.get('w')
  if isinstance(w,torch.Tensor) and w.dtype==torch.float16 and w.ndim==3:y['w']=w.permute(2,0,1).contiguous().float()
  return y
 if isinstance(x,list):return [promote(v) for v in x]
 if isinstance(x,torch.Tensor) and x.dtype==torch.float16:return x.float()
 return x
obj.backend.decoder.params=promote(obj.backend.decoder.params);load=time.perf_counter()-t;print('loaded native CPU',load,obj.backend.dtype,obj.sample_rate,flush=True)
c=next(x for x in json.loads((D.parent/'cases.json').read_text()) if x['id']=='10-long-horror-explainer');text=c['text'];pieces=[]
for a in re.split(r'(?<=[.!?])\s+',text):
 b=''
 for w in a.split():
  if b and len(b)+1+len(w)>130:pieces.append(b);b=''
  b=(b+' '+w).strip()
 if b:pieces.append(b)
assert ''.join(''.join(x.split()) for x in pieces)==''.join(text.split())
p=D/'libra-long-parts';p.mkdir(exist_ok=True);out=[];meta=[];sr=obj.sample_rate;assert sr==24000
for i,s in enumerate(pieces):
 f=p/f'{i:03}.wav';m=p/f'{i:03}.json'
 if f.exists() and m.exists():
  q=json.loads(m.read_text());assert q['text']==s and q['sha256']==hashlib.sha256(f.read_bytes()).hexdigest();a,s2=sf.read(f,dtype='float32');assert s2==sr
 else:
  print('START',i,len(pieces),s,flush=True);t=time.perf_counter();a=np.asarray(obj.synthesize(s,voice='jon',lang='en',seed=42),np.float32).reshape(-1);dt=time.perf_counter()-t;assert len(a)>0 and np.isfinite(a).all() and 'onnxruntime' not in sys.modules;sf.write(f,a,sr,subtype='PCM_16');q={'i':i,'text':s,'audio_s':len(a)/sr,'tts_s':dt,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()};m.write_text(json.dumps(q,ensure_ascii=False,indent=2));print(json.dumps(q,ensure_ascii=False),flush=True);a,s2=sf.read(f,dtype='float32');assert s2==sr
 meta.append(q);out.append(a)
a=np.concatenate([x for i,v in enumerate(out) for x in ([v,np.zeros(2400,np.float32)] if i+1<len(out) else [v])]);f=D/'libra-long-story.wav';sf.write(f,a,sr,subtype='PCM_16');r={'name':'libra','backend':'native Torch eager CPU, BF16 talker, exact stored FP16 codec promoted FP32 with kernel layout conversion','source_revision':(R/'libra-source-rev.txt').read_text(),'audio_s':len(a)/sr,'tts_s':sum(x['tts_s'] for x in meta),'load_s':load,'parts':len(meta),'ref':text,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'file':str(f)};(D/'libra-long.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in r.items() if k!='ref'}),flush=True)
