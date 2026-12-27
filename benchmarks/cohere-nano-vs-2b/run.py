import os,sys,time,json,resource,pathlib,unicodedata,hashlib,difflib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch,soundfile as sf
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
D=pathlib.Path(__file__).resolve().parent; ROOT=D.parent;P=D/'nano-results.jsonl'
done={x['id'] for x in map(json.loads,P.read_text().splitlines()) if x.get('status')=='ok'} if P.exists() else set()
def log(r):
 with P.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps({k:v for k,v in r.items() if k not in ('reference','transcript','text','turns','diff')},ensure_ascii=False),flush=True)
def units(s,lang):
 s=unicodedata.normalize('NFKC',s).casefold();s=' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split())
 return list(s.replace(' ','')) if lang in ('zh','ja','ko') else s.split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,e in enumerate(a,1):
  q=[i]
  for j,k in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(e!=k)))
  p=q
 return p[-1]
cases=[]
for f in map(json.loads,(ROOT/'complex-english/manifest.jsonl').read_text().splitlines()):
 cases.append({**f,'audio':'complex-english/'+f['audio'],'language':'en','suite':'complex English'})
h=json.load(open(ROOT/'two-minute/wav-sha256.json'))
for f in json.load(open(ROOT/'two-minute/manifest.json')):
 cases.append({**f,'id':'120s-'+f['language'],'category':'FLEURS alternating 120s','seconds':f['audio_seconds'],'sha256':h[f['language']]['sha256'],'suite':'14 languages'})
assert len(cases)==24 and len({f['id'] for f in cases})==24
(D/'input-manifest.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2))
torch.set_num_threads(8);torch.set_num_interop_threads(1);torch.manual_seed(42)
t=time.perf_counter();p=AutoProcessor.from_pretrained(str(ROOT/'nano-model'),local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(str(ROOT/'nano-model'),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
log({'type':'load','seconds':time.perf_counter()-t,'threads':torch.get_num_threads(),'parameters':sum(x.numel() for x in m.parameters()),'dtype':str(m.dtype),'torch':torch.__version__})
with torch.inference_mode():
 for f in cases:
  if f['id'] in done:continue
  ap=ROOT/f['audio'];assert hashlib.sha256(ap.read_bytes()).hexdigest()==f['sha256']
  print('ASR_START',f['id'],flush=True);t=time.perf_counter()
  try:
   x=p.apply_transcription_request(str(ap),language=f['language'],transcript_mode='verbatim').to(m.device,dtype=m.dtype);t1=time.perf_counter()
   y=m.generate(**x,num_beams=1,max_new_tokens=512);t2=time.perf_counter()
   hyp=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0];elapsed=time.perf_counter()-t
   a,b=units(f['reference'],f['language']),units(hyp,f['language']);n=edit(a,b);sep='' if f['language'] in ('zh','ja','ko') else ' '
   d=[{'op':op,'reference':sep.join(a[ai:aj]),'recognized':sep.join(b[bi:bj])} for op,ai,aj,bi,bj in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
   log({**f,'status':'ok','preprocess_seconds':t1-t,'generation_seconds':t2-t1,'asr_seconds':elapsed,'rtfx':f['seconds']/elapsed,'chunks':len(x['audio_chunk_index']),'reference_units':len(a),'errors':n,'error_rate':n/len(a),'metric':'CER' if sep=='' else 'WER','sequence_tokens':int(y.shape[-1]),'transcript':hyp,'diff':d,'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
  except Exception as e:log({'id':f['id'],'status':'error','error':repr(e),'seconds':time.perf_counter()-t})
log({'type':'finished'})
