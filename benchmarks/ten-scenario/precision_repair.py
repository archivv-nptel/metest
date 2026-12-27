from bench import *
from s2s_studio.text_normalizer import normalize
r=next(r for r in records('llm') if r.get('id')=='02-precision-t1' and r.get('model')=='lfm' and r.get('mode')=='actual')
txt=normalize(r['reply'],'en');run=tts_load('phonon40');a,sr,first,sec=run(txt)
emit('tts',model='phonon40-normalized',id='02-precision-t1',lang='en',reference=txt,spoken=txt,source_reply=r['reply'],status='ok',seconds=sec,first_pcm_seconds=first,**save('tts-phonon40-normalized-02-precision-t1',a,sr))
