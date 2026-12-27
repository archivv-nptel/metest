import os,sys,pathlib,json,time,unicodedata,hashlib,resource
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import numpy as np,soundfile as sf,torch
from math import gcd
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;W=D.parent;models=sys.argv[1:-1];mode=sys.argv[-1];P=D/('readback-'+mode+'.jsonl');cases={x['id']:x for x in json.loads((D/'cases.json').read_text())}
def log(r):
 print(json.dumps({k:v for k,v in r.items() if k not in ('ref','hyp')},ensure_ascii=False),flush=True)
 with P.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
def norm(s,char):
 s=unicodedata.normalize('NFKC',s).casefold();s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split());return list(s.replace(' ','')) if char else s.split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
rows=[];seen={(r.get('model'),r.get('id')) for r in map(json.loads,P.read_text().splitlines()) if r.get('status')=='ok'} if P.exists() else set()
for model in models:
 for f in sorted((D/model).glob('*.wav')):
  stem=f.stem;matches=[k for k in cases if stem==k or stem.startswith(k+'_') or stem==k+'-audio' or stem.endswith('_'+k)]
  if not matches:continue
  ident=max(matches,key=len);c=cases[ident];kind='omni' if c['lang'] in ('hi','bn','ru') else 'nano'
  if kind==mode and (model,ident) not in seen:rows.append((model,ident,c,f))
if not rows:print('No new files');quit()
torch.set_num_threads(8);torch.set_num_interop_threads(1);t=time.perf_counter();loc=W/('asr-benchmark/nano-model' if mode=='nano' else 's2s-studio/multilingual/models/omni-ctc-300m');p=AutoProcessor.from_pretrained(str(loc),local_files_only=True);m=(AutoModelForSpeechSeq2Seq if mode=='nano' else AutoModelForCTC).from_pretrained(str(loc),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();log({'stage':'load','mode':mode,'seconds':time.perf_counter()-t})
with torch.inference_mode():
 for model,ident,c,f in rows:
  t=time.perf_counter()
  try:
   a,sr=sf.read(f,dtype='float32');a=a.mean(1) if a.ndim==2 else a;assert len(a)>0 and np.isfinite(a).all();g=gcd(sr,16000);z=resample_poly(a,16000//g,sr//g).astype(np.float32);lang=c['lang']
   if mode=='nano':
    x=p.apply_transcription_request(str(f),language=lang,transcript_mode='verbatim').to(m.device,dtype=m.dtype);y=m.generate(**x,num_beams=1,max_new_tokens=512);h=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0]
   else:
    x=p(z,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=p.batch_decode(m(**x).logits.argmax(-1),skip_special_tokens=True)[0]
   char=lang in ('hi','bn','zh','ja','ko');r,b=norm(c['text'],char),norm(h,char);n=edit(r,b);log({'stage':'readback','status':'ok','model':model,'id':ident,'lang':lang,'file':model+'/'+f.name,'sr':sr,'audio_s':len(a)/sr,'ref':c['text'],'hyp':h,'metric':'CER' if char else 'WER','errors':n,'ref_units':len(r),'rate':n/len(r),'asr_s':time.perf_counter()-t,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
  except Exception as e:log({'stage':'readback','status':'error','model':model,'id':ident,'error':repr(e)})
