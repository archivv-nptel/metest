import json,struct,time
import numpy as np,soundfile as sf
from math import gcd
from scipy.signal import resample_poly
from fastapi.testclient import TestClient
from server import create_app,args
from run_benchmark import server,MODEL
with server(MODEL,'mythos-router-ws'):
 with TestClient(create_app(args().parse_args([]))) as client:
  with client.websocket_connect('/ws',headers={'origin':'http://localhost:8765'}) as ws:
   assert ws.receive_json()['type']=='ready';ws.send_json({'type':'mode','mode':'ptt'})
   seq=0
   for lang in ('hi','bn'):
    t=time.perf_counter();ws.send_json({'type':'language','language':lang})
    while True:
     x=ws.receive_json()
     if x['type']=='error':raise RuntimeError(x)
     if x['type']=='language':
      assert x['language']==lang;break
    switch=(time.perf_counter()-t)*1000
    ws.send_json({'type':'start'})
    a,sr=sf.read(f'evidence/{lang}-1-in.wav',dtype='float32');g=gcd(16000,sr);a=resample_poly(a,16000//g,sr//g)
    for off in range(0,len(a),320):ws.send_bytes((np.clip(a[off:off+320],-1,1)*32767).astype('<i2').tobytes())
    ws.send_json({'type':'end'});seq+=1;count=0
    while True:
     msg=ws.receive()
     if msg.get('bytes'):
      assert struct.unpack('<I',msg['bytes'][:4])[0]==seq;count+=1
     elif msg.get('text'):
      x=json.loads(msg['text'])
      if x['type']=='metrics':
       assert x['metrics']['status']=='ok' and count>0;print(json.dumps({'lang':lang,'switch_ms':switch,'frames':count,'metrics':x['metrics']},ensure_ascii=False),flush=True);break
