import os,time,json,pathlib,unicodedata,resource,difflib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
D=pathlib.Path(__file__).resolve().parent
OUT=D/'evidence'
def norm(s,lang):
 s=unicodedata.normalize('NFKC',s).casefold()
 if lang=='zh':return [c for c in s if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
 return ' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split()).split()
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
torch.set_num_threads(6);torch.set_num_interop_threads(1)
t=time.perf_counter();model_dir=D.parent/'asr-benchmark/nano-model';p=AutoProcessor.from_pretrained(str(model_dir),local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(str(model_dir),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
print('ASR model loaded seconds',time.perf_counter()-t,flush=True)
rows=[json.loads(x) for x in (OUT/'results.jsonl').read_text().splitlines()]
done=set()
out=OUT/'asr.jsonl'
if out.exists():done={(x['model'],x['id']) for x in map(json.loads,out.read_text().splitlines()) if x.get('status')=='ok'}
with torch.inference_mode():
 for r in rows:
  if r['lang'] not in ['en','zh'] or r['status']!='ok' or r.get('return_code',0)!=0 or (r['model'],r['id']) in done:continue
  print('ASR_START',r['model'],r['id'],flush=True);t=time.perf_counter()
  try:
   x=p.apply_transcription_request(str(OUT/r['audio']),language=r['lang'],transcript_mode='verbatim').to(m.device,dtype=m.dtype)
   y=m.generate(**x,num_beams=1,max_new_tokens=256);h=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0]
   ref=r['text'];ref=ref.replace('(sigh) ','').replace('(laugh) ','')
   a,b=norm(ref,r['lang']),norm(h,r['lang']);edits=edit(a,b)
   row=dict(model=r['model'],id=r['id'],lang=r['lang'],reference=ref,transcript=h,status='ok',error_count=edits,units=len(a),metric='CER' if r['lang']=='zh' else 'WER',error_rate=edits/max(1,len(a)),asr_seconds=time.perf_counter()-t,edits=[dict(op=op,expected=' '.join(a[i:j]),actual=' '.join(b[k:l])) for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal'])
  except Exception as e:row=dict(model=r['model'],id=r['id'],status='error',error=repr(e))
  with out.open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
  print(json.dumps(row,ensure_ascii=False),flush=True)
