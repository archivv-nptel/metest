import unittest
from s2s_studio.language_router import LanguageRouter
from s2s_studio.llm_client import ServerLLM
class RouterTests(unittest.TestCase):
 def test_same_language_no_reload(self):
  calls=[];r=LanguageRouter(lambda p:calls.append(('stt',p.code)) or object(),lambda p:calls.append(('tts',p.code)) or object())
  r.switch('en');r.switch('en');r.switch('bn');self.assertEqual(calls,[('stt','en'),('tts','en'),('stt','bn'),('tts','bn')]);self.assertEqual(r.active_code,'bn')
 def test_failure_clears_state(self):
  def tts(p):
   if p.code=='bn':raise RuntimeError('missing model')
   return object()
  r=LanguageRouter(lambda p:object(),tts);r.switch('en')
  with self.assertRaises(RuntimeError):r.switch('bn')
  self.assertIsNone(r.active_code);self.assertIsNone(r.stt_engine);self.assertIsNone(r.tts_engine)
  r.switch('en');self.assertEqual(r.active_code,'en')
 def test_sampling_and_thinking(self):
  c=ServerLLM(sampling='user')
  try:
   p=c.payload([],True,2048);self.assertEqual(p['presence_penalty'],1.5);self.assertTrue(p['chat_template_kwargs']['enable_thinking'])
   self.assertEqual(p['max_tokens'],2048)
   self.assertFalse(c.payload([],False)['chat_template_kwargs']['enable_thinking'])
  finally:c.close()
if __name__=='__main__':unittest.main()
