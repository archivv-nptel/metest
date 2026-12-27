import os,json,pathlib,time,unicodedata
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false');import torch,numpy as np,soundfile as sf
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;W=D.parent.parent;r=json.loads((D/'mms-ben-long.json').read_text());x,sr=sf.read(D/'mms-bengali-long-story.wav',dtype='float32');assert sr==16000;torch.set_num_threads(8);torch.set_num_interop_threads(1);loc=W/'s2s-studio/multilingual/models/omni-ctc-300m';p=AutoProcessor.from_pretrained(loc,local_files_only=True);m=AutoModelForCTC.from_pretrained(loc,local_files_only=True,dtype=torch.bfloat16,device_map={'':'cpu'}).eval();h=[];t=time.perf_counter()
with torch.inference_mode():
 for start in range(0,len(x),20*sr):
  z=p(x[start:start+20*sr],sampling_rate=sr,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h.append(p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0])
hyp=' '.join(h);dt=time.perf_counter()-t
def norm(s):return [c for c in unicodedata.normalize('NFKC',s).casefold() if not c.isspace() and unicodedata.category(c)[0] not in 'PS']
a,b=norm(r['ref']),norm(hyp);v=list(range(len(b)+1))
for i,c in enumerate(a,1):
 q=[i]
 for j,d in enumerate(b,1):q.append(min(q[-1]+1,v[j]+1,v[j-1]+(c!=d)))
 v=q
res={'model':'MMS Bengali','hyp':hyp,'ref':r['ref'],'errors':v[-1],'ref_units':len(a),'cer':v[-1]/len(a),'asr_s':dt};(D/'mms-ben-long-readback.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));print({k:v for k,v in res.items() if k not in ('ref','hyp')})
