import os,pathlib,json,soundfile as sf,unicodedata,torch,time,sys
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).parent;M=D.parent/'s2s-studio/multilingual/models/omni-ctc-300m';L=D/'results'/'speech-readback.jsonl';torch.set_num_threads(6);torch.set_num_interop_threads(1)
def norm(s):return [c for c in unicodedata.normalize('NFKC',s).casefold() if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
def edit(a,b):
 p=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  q=[i]
  for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
  p=q
 return p[-1]
def emit(x):
 with L.open('a') as f:f.write(json.dumps(x,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(x,ensure_ascii=False),flush=True)
p=AutoProcessor.from_pretrained(M,local_files_only=True);m=AutoModelForCTC.from_pretrained(M,dtype=torch.bfloat16,local_files_only=True).eval();jobs=[]
for r in json.loads((D/'input'/'manifest.json').read_text()):jobs.append(('source',r['id'],r['source_lang'],D/'input'/r['audio'],r['reference']))
if 'outputs' in sys.argv:
 for model in ['v2','streaming']:
  log=D/'results'/model/'results.jsonl'
  if log.exists():
   for r in map(json.loads,log.read_text().splitlines()):
    if r.get('status')=='ok':jobs.append((model,r['id'],r['target'],D/'results'/model/r['output_audio'],r['translation_text']))
done={(r['model'],r['id'],r['lang']) for r in map(json.loads,L.read_text().splitlines()) if r.get('status')=='ok'} if L.exists() else set()
with torch.inference_mode():
 for model,id,lang,path,ref in jobs:
  if (model,id,lang) in done:continue
  a,sr=sf.read(path,dtype='float32');assert sr==16000;t=time.perf_counter()
  try:
   z=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);pred=p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0];n=edit(norm(ref),norm(pred));emit(dict(model=model,id=id,lang=lang,status='ok',reference=ref,readback=pred,error_count=n,units=len(norm(ref)),cer_pct=100*n/max(1,len(norm(ref))),seconds=time.perf_counter()-t))
  except Exception as ex:emit(dict(model=model,id=id,lang=lang,status='error',error=repr(ex)))
