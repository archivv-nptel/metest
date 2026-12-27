import unittest,struct
import numpy as np
from fastapi.testclient import TestClient
from server import create_app,args
from test_pipeline import MockSTT,MockLLM,MockTTS
class ServerTests(unittest.TestCase):
 def test_push_to_talk_transport(self):
  a=args().parse_args([])
  with TestClient(create_app(a,(MockSTT(),MockLLM(),MockTTS()))) as client:
   self.assertEqual(client.get('/health').status_code,200)
   self.assertIn('S2S Studio',client.get('/').text)
   self.assertIn('registerProcessor',client.get('/worklet.js').text)
   with client.websocket_connect('/ws',headers={'origin':'http://localhost:8765'}) as ws:
    self.assertEqual(ws.receive_json()['type'],'ready')
    ws.send_json({'type':'mode','mode':'ptt'});ws.send_json({'type':'start'});ws.send_bytes(np.ones(1600,dtype='<i2').tobytes());ws.send_json({'type':'end'})
    saw=False
    while True:
     e=ws.receive()
     if e.get('bytes'):
      b=e['bytes'];self.assertEqual(struct.unpack('<I',b[:4])[0],1);saw=True;ws.send_json({'type':'interrupt'})
     elif e.get('text'):
      import json
      d=json.loads(e['text'])
      if d['type']=='metrics':break
    self.assertTrue(saw)
if __name__=='__main__':unittest.main()
