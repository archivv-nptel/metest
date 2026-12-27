import os,time,resource,json,pathlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',OMP_NUM_THREADS='6',TOKENIZERS_PARALLELISM='false')
import numpy as np, onnxruntime as ort, soundfile as sf, re
ort.disable_telemetry_events() # Explicitly disable platform telemetry for local inference.
from scipy.signal import resample_poly
from transformers import AutoProcessor
from math import gcd
root=pathlib.Path('../asr-benchmark').resolve();p=AutoProcessor.from_pretrained(root/'nano-model',local_files_only=True)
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
class Q4:
 def __init__(self,processor=p,dir='models/nano-onnx/onnx',threads=6):
  self.p=processor; o=ort.SessionOptions();o.intra_op_num_threads=threads;o.inter_op_num_threads=1
  self.enc=ort.InferenceSession(str(pathlib.Path(dir)/'encoder_model_q4.onnx'),sess_options=o,providers=['CPUExecutionProvider'])
  self.dec=ort.InferenceSession(str(pathlib.Path(dir)/'decoder_model_merged_q4.onnx'),sess_options=o,providers=['CPUExecutionProvider'])
 def transcribe(self,a,max_tokens=96):
  x=self.p.apply_transcription_request(a,language='en',transcript_mode='clean'); features=x['input_features'].numpy(); ids=x['decoder_input_ids'].numpy(); output=list(ids[0])
  h=self.enc.run(['last_hidden_state'],{'input_features':features})[0]; cache={i.name:np.zeros((1,4 if '.decoder.' in i.name else 8,0,128),np.float32) for i in self.dec.get_inputs() if i.name.startswith('past_key_values.')}
  for i in range(max_tokens):
   outs=self.dec.run(None,{'input_ids':ids,'encoder_hidden_states':h,**cache});tok=int(outs[0][0,-1].argmax());output.append(tok)
   if tok==self.p.tokenizer.eos_token_id:break
   for info,value in zip(self.dec.get_outputs()[1:],outs[1:]):
    key=info.name.replace('present.','past_key_values.')
    if value.shape[2] or cache[key].shape[2]==0:cache[key]=value
   ids=np.array([[tok]],np.int64)
  return self.p.tokenizer.decode(output,skip_special_tokens=True).strip()
if __name__=='__main__':
 t=time.perf_counter();m=Q4(); print(json.dumps({'load_ms':(time.perf_counter()-t)*1000,'threads':6}),flush=True)
 for n,a,ref in inputs():
  for rep in range(2):
   t=time.perf_counter();hyp=m.transcribe(a);print(json.dumps({'backend':'q4-onnx','name':n,'duration_s':len(a)/16000,'repeat':rep,'ms':(time.perf_counter()-t)*1000,'ref':ref,'hyp':hyp,'wer':wer(ref,hyp),'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024}),flush=True)
