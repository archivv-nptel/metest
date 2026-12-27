import os,pathlib,json,sys,torch,soundfile as sf,unicodedata,time,hashlib,math
from scipy.signal import resample_poly
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).parent;O=D/'results'/sys.argv[1];M=D.parent.parent/'s2s-studio/multilingual/models/omni-ctc-300m';L=O/'readback.jsonl';torch.set_num_threads(6);torch.set_num_interop_threads(1)
def norm(s):return [c for c in unicodedata.normalize('NFKC',s).casefold() if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
p=AutoProcessor.from_pretrained(M,local_files_only=True);m=AutoModelForCTC.from_pretrained(M,dtype=torch.bfloat16,local_files_only=True).eval();done={r['id'] for r in map(json.loads,L.read_text().splitlines())} if L.exists() else set()
with torch.inference_mode():
 for r in map(json.loads,(O/'results.jsonl').read_text().splitlines()):
  if r.get('status')!='ok' or r['id'] in done:continue
  src=O/r['output_file'];assert hashlib.sha256(src.read_bytes()).hexdigest()==r['output_sha256'];a,sr=sf.read(src,dtype='float32');assert sr==24000;a=resample_poly(a,2,3);t=time.perf_counter();pieces=[]
  for i in range(0,len(a),20*16000):
   x=a[i:i+20*16000];z=p(x,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);pieces.append(p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0])
  pred=' '.join(pieces);ref=norm(r['translation_text']);n=edit(ref,norm(pred));v=dict(id=r['id'],reference=r['translation_text'],readback=pred,edits=n,units=len(ref),cer_pct=100*n/max(1,len(ref)),seconds=time.perf_counter()-t,method='independent OmniASR 300M CTC, 20s chunks, 24k→16k')
  with L.open('a') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
  print(json.dumps(v,ensure_ascii=False),flush=True)
