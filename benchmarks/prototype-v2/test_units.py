import unittest
from s2s_studio.text_normalizer import normalize
from s2s_studio.chunker import ClauseChunker,ThinkFilter
class Units(unittest.TestCase):
 def test_decimal(self):self.assertEqual(normalize('0.003 mm, 99th, 25%'), 'zero point zero zero three millimeters, ninety-ninth, 25 percent')
 def test_emoji(self):self.assertEqual(normalize('Great! 😄 **hello** (world)'), 'Great! hello world')
 def test_tags(self):
  t=ThinkFilter();res=''.join(t.feed(x) for x in ['<thi','nk>hidden','</th','ink>Hello',' world'])+t.finish()
  self.assertEqual(res,'Hello world')
 def test_clause(self):
  c=ClauseChunker();self.assertEqual(c.feed('The result is 0.003 mm and is quite small, '),['The result is 0.003 mm and is quite'])
  self.assertEqual(c.feed('It matters. '),[]); self.assertEqual(c.finish(),['small, It matters.'])
 def test_first_cap_and_decimal(self):
  c=ClauseChunker();self.assertEqual(c.feed('This is a value 0.'),[])
  self.assertEqual(c.feed('003 mm, '),['This is a value 0.003 mm,'])
  self.assertEqual(normalize('০.০০৩ mm','bn'),'০.০০৩ mm')
 def test_danda(self):
  c=ClauseChunker();self.assertEqual(c.feed('এটি একটি ছোট বাক্য। '),['এটি একটি ছোট বাক্য।'])
 def test_long(self):
  c=ClauseChunker();self.assertTrue(c.feed('word '*31))
if __name__=='__main__':unittest.main()
