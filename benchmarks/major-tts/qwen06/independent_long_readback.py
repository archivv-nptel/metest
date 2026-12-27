import os,sys,json,pathlib,time
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false')
import torch,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from math import gcd
from transformers import AutoProcessor,AutoModelForCTC
D=pathlib.Path(__file__).resolve().parent;W=D.parent;model=sys.argv[1];f=D/model/'10-long-horror-explainer.wav';z,sr=sf.read(f,dtype='float32');g=gcd(sr,16000);x=resample_poly(z,16000//g,sr//g).astype(np.float32);torch.set_num_threads(8);torch.set_num_interop_threads(1);loc=W/'s2s-studio/multilingual/models/omni-ctc-300m';p=AutoProcessor.from_pretrained(str(loc),local_files_only=True);m=AutoModelForCTC.from_pretrained(str(loc),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();rows=[]
with torch.inference_mode():
 for start in range(0,len(x),15*16000):
  a=x[start:start+15*16000];t=time.perf_counter();b=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=p.batch_decode(m(**b).logits.argmax(-1),skip_special_tokens=True)[0];row={'start_s':start/16000,'end_s':(start+len(a))/16000,'hyp':h,'asr_s':time.perf_counter()-t};rows.append(row);print(json.dumps(row,ensure_ascii=False),flush=True)
(D/model/'independent-long-omniasr.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
