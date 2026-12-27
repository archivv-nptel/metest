import os,time,json,resource,pathlib,re
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
import numpy as np,torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
from math import gcd
root=pathlib.Path(__file__).resolve().parents[3]/'asr-benchmark'
torch.set_num_threads(6);torch.set_num_interop_threads(1)
proc=AutoProcessor.from_pretrained(root/'nano-model',local_files_only=True)
m=AutoModelForSpeechSeq2Seq.from_pretrained(root/'nano-model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
try:encoder=m.get_encoder()
except (AttributeError,NotImplementedError):encoder=None
enc_timer=[]
def before(*a):enc_timer.append([time.perf_counter(),None])
def after(*a):enc_timer[-1][1]=time.perf_counter()
if encoder is not None:encoder.register_forward_pre_hook(before);encoder.register_forward_hook(after)
def fixtures():
 for name,dur in [('short',3),('clean',6),('technical',12)]:
  a,sr=sf.read(root/'samples'/f'{name}.wav',dtype='float32');g=gcd(sr,16000);a=resample_poly(a,16000//g,sr//g);a=np.pad(a,(0,dur*16000-len(a)));yield name,a,(root/'samples'/f'{name}.txt').read_text().strip()
def emit(row):
 print(json.dumps(row),flush=True)
 with open('evidence/stt-sweep.jsonl','a') as f:f.write(json.dumps(row)+'\n')
with torch.inference_mode():
 for threads in (4,6,8,9):
  torch.set_num_threads(threads)
  for name,a,ref in fixtures():
   for repeat in range(3):
    enc_timer.clear();t=time.perf_counter();x=proc.apply_transcription_request(a,language='en',transcript_mode='clean').to(m.device,dtype=m.dtype);prep=(time.perf_counter()-t)*1000
    shapes={k:list(v.shape) for k,v in x.items() if hasattr(v,'shape')}
    start=time.perf_counter();y=m.generate(**x,num_beams=1,max_new_tokens=96);gen=(time.perf_counter()-start)*1000
    h=proc.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0];enc=sum((b-a)*1000 for a,b in enc_timer if b is not None) if enc_timer else None
    emit(dict(backend='native BF16',threads=threads,inter_threads=torch.get_num_interop_threads(),case=name,repeat=repeat,duration_s=len(a)/16000,preprocess_ms=prep,gen_ms=gen,encoder_ms=enc,nonencoder_gen_ms=gen-enc if enc is not None else None,total_ms=(time.perf_counter()-t)*1000,shapes=shapes,ref=ref,hyp=h,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
