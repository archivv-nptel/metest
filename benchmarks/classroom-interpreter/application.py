import os,sys,time,json,pathlib,math,subprocess
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',HF_HUB_DISABLE_TELEMETRY='1',OMP_NUM_THREADS='6')
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;O=D/'audio';P=D/'application-turns.jsonl';Q=json.loads((D/'application.json').read_text())
def rec():return {r['id']:r for r in map(json.loads,P.read_text().splitlines()) if r.get('id')} if P.exists() else {}
def emit(r):
 with P.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(r,ensure_ascii=False),flush=True)
def pcm(path):
 a,sr=sf.read(path,dtype='float32');return resample_poly(a,16000//math.gcd(16000,sr),sr//math.gcd(16000,sr)).astype(np.float32) if sr!=16000 else a
def translate(stage):
 import torch
 from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
 torch.set_num_threads(6);torch.set_num_interop_threads(1)
 st=time.perf_counter();p=SeamlessM4TProcessor.from_pretrained('/tmp/seamless-bf16',local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained('/tmp/seamless-bf16',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval();print('TRANSLATION_LOAD',time.perf_counter()-st,flush=True)
 def work(id,src,target):
  old=rec()
  if id in old and (O/old[id]['audio']).exists():return old[id]
  st=time.perf_counter()
  srcrow=old[src];a=pcm(O/srcrow['audio']);z=p(audio=a,sampling_rate=16000,return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**z,tgt_lang=target,text_num_beams=1,text_do_sample=False,text_max_new_tokens=160,speech_do_sample=False,return_intermediate_token_ids=True)
  txt=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav)>1000 and np.isfinite(wav).all()
  name=id+'.wav';sf.write(O/name,wav,16000,subtype='PCM_16')
  r=dict(id=id,source=src,target=target,source_audio=srcrow['audio'],translation_text=txt,seconds=time.perf_counter()-st,audio=name,audio_seconds=len(wav)/16000);emit(r);return r
 if stage=='review':
  work('app-01-reply-clean-spanish','app-01-reply-clean','spa');work('app-07-verification-spanish','app-07-verification','spa');return
 for i in range(1,len(Q)+1):
  b=f'app-{i:02d}'
  if stage=='incoming':work(b+'-spanish',b+'-source','spa');work(b+'-english',b+'-spanish','eng')
  else:work(b+'-reply-spanish',b+'-reply','spa')
def speak(stage):
 import run_lesson as run
 run.L=P;run.load()
 if stage=='sources':
  for i,txt in enumerate(Q,1):run.speak(f'app-{i:02d}-source','Student',txt,{'application':'fictional museum visitor source'})
 else:
  proc,c=run.server()
  try:
   for i in range(1,len(Q)+1):
    b=f'app-{i:02d}';old=rec()
    if b+'-reply' in old:continue
    r=old[b+'-english'];hyp,asec=run.asr(pcm(O/r['audio']),16000)
    ans,meta=run.generate(c,'You are a female English-speaking museum information clerk in a fictional roleplay. Facts: Saturday hours ten in the morning to five in the afternoon. The quiet courtyard has benches. The science exhibition Ocean Life is on the ground floor; start at the coral display. Main exhibits accessible, lift beside reception, accessible entrance on Oak Street, ask reception for assistance. Regular ticket eight pounds, student ticket five pounds with student ID. No real bookings or purchases. Answer only the visitor question in 30 to 45 natural words, using only these facts. Never invent information.',hyp)
    run.speak(b+'-reply','Teacher',ans,dict(translation_recognized=hyp,translation_stt_seconds=asec,**meta))
  finally:proc.terminate();proc.wait(timeout=20);c.close()
if __name__=='__main__':
 stage=sys.argv[1]
 if stage in ('incoming','outgoing','review'):translate(stage)
 else:speak(stage)
