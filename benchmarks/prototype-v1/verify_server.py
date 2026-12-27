"""Headless verification of actual FastAPI WebSocket + real hot model engines."""
import json,struct,time
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from fastapi.testclient import TestClient
from server import create_app,args
a=args().parse_args(['--stt-backend','q4-onnx'])
with TestClient(create_app(a)) as client:
 print('HTTP',client.get('/health').json(),len(client.get('/').content),len(client.get('/worklet.js').content),flush=True)
 with client.websocket_connect('/ws',headers={'origin':'http://localhost:8765'}) as ws:
  assert ws.receive_json()['type']=='ready'
  ws.send_json({'type':'mode','mode':'ptt'});ws.send_json({'type':'start'})
  x,sr=sf.read('evidence/user-1.wav',dtype='float32');x=resample_poly(x,2,3)
  for off in range(0,len(x),320):
   ws.send_bytes((np.clip(x[off:off+320],-1,1)*32767).astype('<i2').tobytes())
  start=time.perf_counter();ws.send_json({'type':'end'})
  count=0;first=None;transcript=None;metrics=None;chunks=[]
  while metrics is None:
   e=ws.receive()
   if e.get('bytes'):
    b=e['bytes'];assert struct.unpack('<I',b[:4])[0]==1
    if first is None:first=(time.perf_counter()-start)*1000
    chunks.append(np.frombuffer(b[4:],dtype='<i2').copy());count+=1
   elif e.get('text'):
    d=json.loads(e['text'])
    if d['type']=='transcript':transcript=d['text']
    if d['type']=='metrics':metrics=d['metrics']
  assert count>0 and metrics['status']=='ok' and transcript
  sf.write('evidence/real-websocket-reply.wav',np.concatenate(chunks),24000,subtype='PCM_16')
  print(json.dumps({'real_engines':True,'transport':'ASGI TestClient websocket','frames':count,'first_received_ms':first,'transcript':transcript,'metrics':metrics}),flush=True)
