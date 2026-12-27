import os,time,json,pathlib,unicodedata
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;O=D/'evidence'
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
with torch.inference_mode():
 for r in map(json.loads,(O/'results.jsonl').read_text().splitlines()):
  if r['lang'] not in ('hi','bn') or r['status']!='ok':continue
  a,sr=sf.read(O/r['audio'],dtype='float32');assert sr==24000;a=resample_poly(a,2,3)
  t=time.perf_counter();z=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0]
  ref=r['text'];n=edit(norm(ref),norm(h));row=dict(model=r['model'],id=r['id'],lang=r['lang'],reference=ref,transcript=h,status='ok',error_count=n,units=len(norm(ref)),metric='CER',error_rate=n/max(1,len(norm(ref))),asr_seconds=time.perf_counter()-t,recognizer='OmniASR CTC 300M BF16',note='unsupported-language diagnostic, not validated support')
  with (O/'asr.jsonl').open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush()
  print(json.dumps(row,ensure_ascii=False),flush=True)
