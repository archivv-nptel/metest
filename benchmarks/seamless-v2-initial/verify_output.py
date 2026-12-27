import os,time,json,pathlib,unicodedata
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch,soundfile as sf
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
def norm(s):return [c for c in unicodedata.normalize('NFKC',s).casefold() if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
torch.set_num_threads(6);torch.set_num_interop_threads(1)
md=D.parent/'s2s-studio/multilingual/models/omni-ctc-300m'
p=AutoProcessor.from_pretrained(str(md),local_files_only=True);m=AutoModelForCTC.from_pretrained(str(md),dtype=torch.bfloat16,local_files_only=True).eval()
out=E/'target-asr.jsonl';done={(x['kind'],x['lang'],x['chunk']) for x in map(json.loads,out.read_text().splitlines()) if x.get('status')=='ok'} if out.exists() else set()
with torch.inference_mode():
 for r in map(json.loads,(E/'translation.jsonl').read_text().splitlines()):
  if r.get('status')!='ok' or r['lang'] not in ('hin','ben') or (r['kind'],r['lang'],r['chunk']) in done:continue
  a,sr=sf.read(E/r['audio'],dtype='float32');assert sr==16000
  t=time.perf_counter();z=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0]
  ref=r['translation_text'];n=edit(norm(ref),norm(h));row=dict(kind=r['kind'],lang=r['lang'],chunk=r['chunk'],reference=ref,raw_recognized_speech=h,status='ok',error_count=n,units=len(norm(ref)),cer=n/max(1,len(norm(ref))),asr_seconds=time.perf_counter()-t,recognizer='OmniASR CTC 300M BF16')
  with out.open('a',encoding='utf8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
  print(json.dumps(row,ensure_ascii=False),flush=True)
