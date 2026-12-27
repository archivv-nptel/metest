import os,json,pathlib,time,resource,unicodedata,hashlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch, numpy as np,soundfile as sf
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
out=pathlib.Path('two-minute'); out.mkdir(exist_ok=True)
results=out/'results.jsonl'; done={r.get('language') for r in map(json.loads,results.read_text().splitlines()) if r.get('status')=='ok'} if results.exists() else set()
def log(r):
 with results.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n'); f.flush(); os.fsync(f.fileno())
 print(json.dumps({k:v for k,v in r.items() if k not in ('reference','transcript')},ensure_ascii=False),flush=True)
def units(s,lang):
 s=unicodedata.normalize('NFKC',s).casefold(); s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split())
 return list(s.replace(' ','')) if lang in ('zh','ja','ko') else s.split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,e in enumerate(a,1):
  q=[i]
  for j,k in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(e!=k)))
  p=q
 return p[-1]
fixtures=json.load(open('fixtures.json'))['samples']
langs=['en','ar','de','el','es','fr','it','ja','ko','nl','pl','pt','vi','zh']
manifest=[]
for lang in langs:
 fs=[f for f in fixtures if f['language']==lang]
 waves=[]
 for f in fs:
  path=pathlib.Path('model/tests')/f['audio'];assert hashlib.sha256(path.read_bytes()).hexdigest()==f['audio_sha256']
  x,sr=sf.read(path,dtype='float32');assert sr==16000 and x.ndim==1
  waves.append(x)
 # Repeat two full clips, then fill exactly to 120s with silence; no truncated speech.
 seq=[]; refs=[]; ids=[]; n=0; i=0; target=120*16000
 while n+len(waves[i%2])<=target:
  j=i%2; seq.append(waves[j]); n+=len(waves[j]); refs.append(fs[j]['reference']);ids.append(fs[j]['sample_id']);i+=1
 seq.append(np.zeros(target-n,dtype=np.float32))
 path=out/(lang+'.wav'); sf.write(path,np.concatenate(seq),16000,subtype='PCM_16');assert sf.info(path).frames==target
 manifest.append({'language':lang,'audio':str(path),'audio_seconds':120,'speech_fixture_seconds':n/16000,'trailing_pad_seconds':(target-n)/16000,'fixture_ids':ids,'reference':' '.join(refs)})
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
torch.set_num_threads(8);torch.set_num_interop_threads(1);torch.manual_seed(42)
t=time.perf_counter(); p=AutoProcessor.from_pretrained('model',local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained('model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
log({'type':'load','seconds':time.perf_counter()-t,'threads':torch.get_num_threads(),'torch':torch.__version__,'device':str(m.device),'dtype':str(m.dtype),'parameters':sum(x.numel() for x in m.parameters())})
with torch.inference_mode():
 for f in manifest:
  lang=f['language']
  if lang in done: continue
  print('START '+lang,flush=True)
  t=time.perf_counter()
  try:
   x=p.apply_transcription_request(f['audio'],language=lang,transcript_mode='verbatim').to(m.device,dtype=m.dtype); t1=time.perf_counter()
   y=m.generate(**x,num_beams=1,max_new_tokens=512); t2=time.perf_counter()
   hyp=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0]; elapsed=time.perf_counter()-t
   a,b=units(f['reference'],lang),units(hyp,lang);error=edit(a,b)
   log({**f,'status':'ok','preprocess_seconds':t1-t,'generate_seconds':t2-t1,'total_seconds':elapsed,'rtfx':120/elapsed,'chunks':len(x['audio_chunk_index']),'sequence_tokens':int(y.shape[-1]),'metric':'CER' if lang in ('zh','ja','ko') else 'WER','errors':error,'reference_units':len(a),'error_rate':error/len(a),'transcript':hyp,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
  except Exception as e:
   log({**f,'status':'error','error':repr(e),'total_seconds':time.perf_counter()-t})
log({'type':'finished'})
