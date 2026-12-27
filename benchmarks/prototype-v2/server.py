import argparse,asyncio,os,time,struct
from pathlib import Path
from contextlib import asynccontextmanager
import numpy as np
from fastapi import FastAPI,WebSocket,WebSocketDisconnect
from fastapi.responses import FileResponse
from s2s_studio.vad import VAD
from s2s_studio.pipeline import Pipeline

ROOT=Path(__file__).resolve().parent
def args():
 p=argparse.ArgumentParser();p.add_argument('--stt-backend',choices=['bf16'],default='bf16');p.add_argument('--llm-backend',choices=['server','local'],default='server')
 p.add_argument('--stt-model',default=str(ROOT.parents[2]/'asr-benchmark/nano-model'));p.add_argument('--tts-model',default=str(ROOT.parents[2]/'asr-benchmark/phonon40/model'))
 p.add_argument('--voices',default=str(ROOT.parents[2]/'asr-benchmark/complex-english/voices'));p.add_argument('--llm-model',default=str(ROOT.parents[1]/'models/llm/LFM3-1.7B-Q4_K_M.gguf'))
 p.add_argument('--llama-port',type=int,default=8081);p.add_argument('--sampling',choices=['greedy','user'],default='greedy');p.add_argument('--onnx-dir',default=str(ROOT/'models/nano-onnx/onnx'));p.add_argument('--stt-threads',type=int,default=6);p.add_argument('--llm-threads',type=int,default=4);p.add_argument('--tts-threads',type=int,default=3)
 p.add_argument('--fast',action=argparse.BooleanOptionalAction,default=True,help='short first sentence and native LLM abort callback');p.add_argument('--pin',action=argparse.BooleanOptionalAction,default=True,help='disjoint CPU affinity for LLM and TTS on Linux');p.add_argument('--host',default='127.0.0.1');p.add_argument('--port',type=int,default=8765);return p
def engines(a):
 os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',OMP_NUM_THREADS=str(a.stt_threads),RAYON_NUM_THREADS=str(a.tts_threads))
 from s2s_studio.stt_engine import STT
 from s2s_studio.llm_engine import LLM
 from s2s_studio.tts_engine import TTS
 stt=STT(a.stt_model,a.stt_threads,a.stt_backend,a.onnx_dir)
 cpus=sorted(os.sched_getaffinity(0)) if a.pin and hasattr(os,'sched_getaffinity') else []
 if len(cpus)>=a.llm_threads+a.tts_threads:
  lm_cpu=set(cpus[:a.llm_threads]);tt_cpu=set(cpus[-a.tts_threads:])
 else:lm_cpu=tt_cpu=None
 try:
  if lm_cpu:os.sched_setaffinity(0,lm_cpu)
  if a.llm_backend=='server':
   from s2s_studio.llm_client import ServerLLM
   llm=ServerLLM(a.llama_port,sampling=a.sampling);llm.warm()
  else:llm=LLM(a.llm_model,a.llm_threads,a.llm_backend);llm.affinity=lm_cpu;llm.fast=a.fast
  if tt_cpu:os.sched_setaffinity(0,tt_cpu)
  tts=TTS(a.tts_model,a.voices,a.tts_threads);tts.affinity=tt_cpu
 finally:
  if cpus:os.sched_setaffinity(0,set(cpus))
 return stt,llm,tts
def create_app(a,loaded=None):
 @asynccontextmanager
 async def lifespan(app):
  app.state.router=None
  if loaded is None and a.llm_backend=='server':
   from s2s_studio.language_router import make_router
   from s2s_studio.llm_client import ServerLLM
   os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',RAYON_NUM_THREADS=str(a.tts_threads))
   app.state.router=make_router(ROOT.parents[2]/'asr-benchmark',ROOT.parents[1]/'multilingual/models',a.stt_threads)
   app.state.router.switch('en');app.state.llm=ServerLLM(a.llama_port,sampling=a.sampling);app.state.llm.warm()
   app.state.engines=None
  else:app.state.engines=loaded or engines(a)
  app.state.client=asyncio.Lock()
  try:yield
  finally:
   if app.state.router:app.state.llm.close()
 app=FastAPI(lifespan=lifespan)
 @app.get('/')
 async def index():return FileResponse(ROOT/'static/index.html')
 @app.get('/worklet.js')
 async def worklet():return FileResponse(ROOT/'static/worklet.js',media_type='application/javascript')
 @app.get('/health')
 async def health():return {'ready':True,'sample_rate':24000,'stt':a.stt_backend,'llm':a.llm_backend}
 @app.websocket('/ws')
 async def ws(socket:WebSocket):
  # Deliberately single local session: bounded CPU, no cross-tenant model state.
  origin=socket.headers.get('origin','')
  if origin and origin.split('://')[-1].split(':')[0] not in ('127.0.0.1','localhost','[::1]'):
   await socket.close(code=1008);return
  if app.state.client.locked():await socket.close(code=1013);return
  async with app.state.client:
   await socket.accept();lock=asyncio.Lock();closed=False
   async def emit(e):
    if closed:return
    async with lock:
     if e['type']=='pcm':
      pcm=np.clip(e['pcm'],-1,1);raw=(pcm*32767).astype('<i2').tobytes()
      await socket.send_bytes(struct.pack('<I',e['turn_id'])+raw)
     else:await socket.send_json(e)
   router=app.state.router
   if router:
    router.switch('en');app.state.llm.lang='en';pipe=Pipeline(router.stt_engine,app.state.llm,router.tts_engine,emit)
   else:pipe=Pipeline(*app.state.engines,emit)
   vad=VAD();mode='handsfree';ptt=[];recording=False
   await emit({'type':'ready','sample_rate':pipe.tts.sample_rate})
   try:
    while True:
     msg=await socket.receive()
     if msg['type']=='websocket.disconnect':break
     if msg.get('text'):
      import json
      d=json.loads(msg['text']);kind=d.get('type')
      if kind=='voice' and d.get('voice') in ('Easton','Zoey','Maeve','The Thing Under the Stairs'):pipe.voice=d['voice']
      elif kind=='thinking':
       pipe.thinking=bool(d.get('enabled',False)) and bool(getattr(pipe.llm,'supports_thinking',False))
      elif kind=='language' and router:
       code=d.get('language','en')
       from s2s_studio.language_router import REGISTRY
       if code not in REGISTRY:await emit({'type':'error','text':'Unsupported language'});continue
       if code==router.active_code:pipe.thinking=False;await emit({'type':'language','language':code});continue
       await pipe.close();seq=pipe.seq;pipe.stt=pipe.tts=None
       vad.reset();ptt=[];recording=False
       await emit({'type':'state','state':'Loading language'})
       try:
        await asyncio.to_thread(router.switch,code)
       except Exception:
        await emit({'type':'error','text':'Language model load failed'});break
       app.state.llm.lang=code;await asyncio.to_thread(app.state.llm.warm)
       pipe=Pipeline(router.stt_engine,app.state.llm,router.tts_engine,emit);pipe.seq=seq;pipe.lang=code
       await emit({'type':'language','language':code})
      elif kind=='mode':
       mode=d.get('mode','handsfree');vad.reset();ptt=[];recording=False
      elif kind=='start' and mode=='ptt':
       await pipe.interrupt();ptt=[];recording=True
      elif kind=='end' and mode=='ptt' and recording:
       recording=False
       if ptt:await pipe.start(np.concatenate(ptt),time.perf_counter());ptt=[]
      elif kind=='interrupt':await pipe.interrupt()
     elif msg.get('bytes'):
      b=msg['bytes']
      if len(b)>32000 or len(b)%2:continue
      pcm=np.frombuffer(b,dtype='<i2').astype(np.float32)/32768
      if mode=='ptt':
       if recording:
        ptt.append(pcm)
        if sum(len(x) for x in ptt)>=400000:recording=False;await pipe.start(np.concatenate(ptt)[:400000]);ptt=[]
      else:
       for kind,sample,data in vad.push(pcm):
        if kind=='start':await pipe.interrupt()
        elif kind=='end':
         eos=time.perf_counter()-(vad.samples-sample)/16000;await pipe.start(data,eos)
   except (WebSocketDisconnect,RuntimeError):pass
   finally:
    closed=True;await pipe.close()
 return app
if __name__=='__main__':
 import uvicorn
 a=args().parse_args();uvicorn.run(create_app(a),host=a.host,port=a.port)
