import json,urllib.request,urllib.error,os,zipfile,io
from pathlib import Path
root=Path('/tmp/compact-tts')
for repo in ['n4ze3m/tiny-voca','ampixa/sanoTTS','Ekam/Libra-TTS','tencent/LIVoice-Simul-0.6B']:
 try:
  with urllib.request.urlopen('https://huggingface.co/api/models/'+repo, timeout=30) as r: m=json.load(r)
  with urllib.request.urlopen('https://huggingface.co/api/models/'+repo+'/tree/'+m['sha']+'?recursive=true&expand=true',timeout=60) as r: items=json.load(r)
  (root/(repo.split('/')[-1]+'.json')).write_text(json.dumps({'id':repo,'sha':m['sha'],'gated':m.get('gated'),'items':items},indent=2))
  print(repo,m['sha'],m.get('gated'),len(items),flush=True)
  for x in items:
   if repo!='ampixa/sanoTTS' or any(z in x['path'] for z in ['heart-nano','bn-nano','hi-nano','zh-nano','heart-','hfc-26k']):
    if x.get('type')=='file': print(x['path'],x['size'],flush=True)
 except Exception as e: print(repo,type(e).__name__,str(e),flush=True)
for repo,branch in [('n4ze3m/tiny-voca','main'),('ekambrar100/Libra-TTS','main')]:
 try:
  url=f'https://codeload.github.com/{repo}/zip/refs/heads/{branch}'
  with urllib.request.urlopen(url,timeout=60) as r: data=r.read()
  z=zipfile.ZipFile(io.BytesIO(data)); z.extractall(root/'src');print('SOURCE',repo,len(data),flush=True)
 except Exception as e: print('source error',repo,str(e),flush=True)
