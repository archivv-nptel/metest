import os,time,resource,inspect,json,pathlib
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',RAYON_NUM_THREADS='4',OMP_NUM_THREADS='4')
import ptts,numpy as np
p=pathlib.Path('../asr-benchmark').resolve()
t=time.perf_counter();tts=ptts.TTS(str(p/'phonon40/model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(p/'complex-english/voices'),seed=42)
print('load',time.perf_counter()-t,'rate',tts.sample_rate,flush=True)
for i in range(3):
 t=time.perf_counter()
 with tts.stream('Good morning, how can I help you with that today?',voice='Easton') as audio:
  print('audio API',type(audio),[n for n in dir(audio) if not n.startswith('_')],flush=True)
  for j,chunk in enumerate(audio):
   if j==0: print('first',time.perf_counter()-t,type(chunk),getattr(chunk,'dtype',None),getattr(chunk,'shape',None),flush=True)
 print('done',time.perf_counter()-t,'peak',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
