import os,pathlib,json,soundfile as sf,unicodedata,torch,time
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).parent;M=D.parent/'s2s-studio/multilingual/models/omni-ctc-300m';O=D/'results'/'streaming-english';L=O/'readback.jsonl';torch.set_num_threads(6);torch.set_num_interop_threads(1)
def norm(s):return [c for c in unicodedata.normalize('NFKC',s).casefold() if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
p=AutoProcessor.from_pretrained(M,local_files_only=True);m=AutoModelForCTC.from_pretrained(M,dtype=torch.bfloat16,local_files_only=True).eval();done={(r['id'],r['target'],r.get('speaker_id',0)) for r in map(json.loads,L.read_text().splitlines())} if L.exists() else set()
with torch.inference_mode():
 for r in map(json.loads,(O/'results.jsonl').read_text().splitlines()):
  if r.get('status')!='ok' or (r['id'],r['target'],r.get('speaker_id',0)) in done:continue
  a,sr=sf.read(O/r['output_audio'],dtype='float32');t=time.perf_counter();z=p(a,sampling_rate=sr,return_tensors='pt').to('cpu',dtype=torch.bfloat16);pred=p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0];n=edit(norm(r['translation_text']),norm(pred));x=dict(id=r['id'],target=r['target'],speaker_id=r.get('speaker_id',0),reference=r['translation_text'],readback=pred,edits=n,units=len(norm(r['translation_text'])),cer_pct=100*n/max(1,len(norm(r['translation_text']))),seconds=time.perf_counter()-t)
  with L.open('a') as f:f.write(json.dumps(x,ensure_ascii=False)+'\n')
  print(json.dumps(x,ensure_ascii=False),flush=True)
