import asyncio,time,unittest, numpy as np
from s2s_studio.pipeline import Pipeline
class MockSTT:
 def transcribe(self,a,stop):return 'Hello'
class MockLLM:
 def generate(self,h,t,stop):
  for _ in range(8):
   if stop.is_set():return
   time.sleep(.02);yield 'This is some usable text, and the rest is coming now. '
class MockTTS:
 sample_rate=24000
 def stream(self,t,v,stop):
  for _ in range(30):
   if stop.is_set():return
   time.sleep(.01);yield np.zeros(1920,np.float32)
class PipelineTests(unittest.IsolatedAsyncioTestCase):
 async def test_cancel_no_leak(self):
  seen=[];first=asyncio.Event()
  async def emit(e):
   seen.append((e['type'],e.get('turn_id')))
   if e['type']=='pcm':first.set()
  p=Pipeline(MockSTT(),MockLLM(),MockTTS(),emit);a=await p.start(np.ones(1000));await asyncio.wait_for(first.wait(),2)
  await p.interrupt();b=await p.start(np.ones(1000));await asyncio.wait_for(asyncio.gather(a.task,b.task),10)
  idx=seen.index(('interrupt',a.id));self.assertNotIn(('pcm',a.id),seen[idx+1:]);self.assertEqual(a.metrics['status'],'interrupted');self.assertEqual(b.metrics['status'],'ok');self.assertLess(a.metrics['Barge_In_Abort_ms'],300)
 async def test_empty(self):
  class Empty:
   def transcribe(self,a,stop):return ''
  async def emit(e):pass
  p=Pipeline(Empty(),MockLLM(),MockTTS(),emit);a=await p.start(np.zeros(100));await a.task;self.assertEqual(a.metrics['status'],'empty')
