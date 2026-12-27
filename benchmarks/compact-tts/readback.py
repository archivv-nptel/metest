import pathlib,sys,os,json,time,unicodedata,resource,hashlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import numpy as np,soundfile as sf,torch
from math import gcd
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;W=D.parent; kind=sys.argv[1];subset=sys.argv[2] if len(sys.argv)>2 else 'all'
P=D/f'readback-{kind}.jsonl'
def log(r):
 with P.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
 print(json.dumps({k:v for k,v in r.items() if k not in ('reference','transcript')},ensure_ascii=False),flush=True)
def norm(s,char):
 s=unicodedata.normalize('NFKC',s).casefold();s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split());return list(s.replace(' ','')) if char else s.split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
rows={}
for f in D.glob('*.jsonl'):
 if f.name.startswith('readback'):continue
 for r in map(json.loads,f.read_text().splitlines()):
  if r.get('stage')=='tts' and r.get('status')=='ok' and ((r['lang'] in ('en','zh'))==(kind=='nano')) and (subset=='all' or (r['model']=='libra')==(subset=='libra')):rows[r['file']]=r
seen={r['file'] for r in map(json.loads,P.read_text().splitlines()) if r.get('status')=='ok'} if P.exists() else set()
if not any(k not in seen for k in rows): print('nothing to do');quit()
torch.set_num_threads(8);torch.set_num_interop_threads(1);t=time.perf_counter()
loc=W/('asr-benchmark/nano-model' if kind=='nano' else 's2s-studio/multilingual/models/omni-ctc-300m')
p=AutoProcessor.from_pretrained(str(loc),local_files_only=True);m=(AutoModelForSpeechSeq2Seq if kind=='nano' else AutoModelForCTC).from_pretrained(str(loc),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();log({'stage':'load','recognizer':kind,'seconds':time.perf_counter()-t})
with torch.inference_mode():
 for k,r in rows.items():
  if k in seen:continue
  f=D/'wav'/k;assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];t=time.perf_counter()
  try:
   if kind=='nano':
    x=p.apply_transcription_request(str(f),language=r['lang'],transcript_mode='verbatim').to(m.device,dtype=m.dtype)
    y=m.generate(**x,num_beams=1,max_new_tokens=512);h=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0]
   else:
    a,sr=sf.read(f,dtype='float32');g=gcd(sr,16000);a=resample_poly(a,16000//g,sr//g);x=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=p.batch_decode(m(**x).logits.argmax(-1),skip_special_tokens=True)[0]
   a,b=norm(r['reference'],r['lang']!='en'),norm(h,r['lang']!='en');n=edit(a,b);log({'stage':'readback','status':'ok','file':k,'model':r['model'],'id':r['id'],'lang':r['lang'],'reference':r['reference'],'transcript':h,'recognizer':kind,'metric':'WER' if r['lang']=='en' else 'CER','errors':n,'ref_units':len(a),'rate':n/len(a),'seconds':time.perf_counter()-t,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
  except Exception as e:log({'stage':'readback','status':'error','file':k,'error':repr(e)})
