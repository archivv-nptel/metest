import requests,pathlib,json,hashlib,time
d=pathlib.Path('/tmp/breeze-ten');d.mkdir(exist_ok=True);p=d/'model.gguf';part=d/'model.part'
meta=json.loads(pathlib.Path('metadata/breeze.json').read_text());item=next(x for x in meta['siblings'] if x['rfilename']=='breeze-tts-2-q4_k.gguf')
sha=item['lfs']['sha256'];t=time.perf_counter();h=hashlib.sha256()
with requests.get('https://huggingface.co/HoppouAI/Breeze-TTS-2.cpp/resolve/'+meta['sha']+'/'+item['rfilename']+'?download=true',stream=True,timeout=(30,180)) as r:
 r.raise_for_status();n=0
 with part.open('wb') as f:
  for b in r.iter_content(8*1024*1024):
   f.write(b);h.update(b);n+=len(b)
   if n%(256*1024**2)<8*1024**2:print(n,round(time.perf_counter()-t,2),flush=True)
assert part.stat().st_size==item['size'] and h.hexdigest()==sha
part.rename(p);pathlib.Path('metadata/breeze-verified.json').write_text(json.dumps(dict(bytes=p.stat().st_size,sha256=sha,seconds=time.perf_counter()-t,revision=meta['sha'])));print('VERIFIED',p.stat().st_size,sha,flush=True)
