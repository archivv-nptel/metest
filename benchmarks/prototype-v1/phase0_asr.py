import os,sys,time,json,resource,pathlib,re
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',OMP_NUM_THREADS='6',TOKENIZERS_PARALLELISM='false')
import numpy as np,torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
from math import gcd
root=pathlib.Path('../asr-benchmark').resolve()
torch.set_num_threads(6);torch.set_num_interop_threads(1)
p=AutoProcessor.from_pretrained(root/'nano-model',local_files_only=True)
def inputs():
 for name,dur in [('short',3),('clean',6),('technical',12)]:
  a,sr=sf.read(root/'samples'/f'{name}.wav',dtype='float32');g=gcd(sr,16000);a=resample_poly(a,16000//g,sr//g);a=np.pad(a,(0,dur*16000-len(a)));yield name,a,(root/'samples'/f'{name}.txt').read_text().strip()
def wer(a,b):
 a=re.findall(r"\w+",a.lower());b=re.findall(r"\w+",b.lower());v=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  w=[i]
  for j,y in enumerate(b,1):w.append(min(w[-1]+1,v[j]+1,v[j-1]+(x!=y)))
  v=w
 return v[-1]/len(a)
t=time.perf_counter();m=AutoModelForSpeechSeq2Seq.from_pretrained(root/'nano-model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
print(json.dumps({'load_ms':(time.perf_counter()-t)*1000,'threads':6}),flush=True)
with torch.inference_mode():
 for n,a,ref in inputs():
  for repeat in range(2):
   t=time.perf_counter();x=p.apply_transcription_request(a,language='en',transcript_mode='clean').to(m.device,dtype=m.dtype);y=m.generate(**x,num_beams=1,max_new_tokens=96);hyp=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0];print(json.dumps({'backend':'bf16','name':n,'duration_s':len(a)/16000,'repeat':repeat,'ms':(time.perf_counter()-t)*1000,'ref':ref,'hyp':hyp,'wer':wer(ref,hyp),'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024}),flush=True)
