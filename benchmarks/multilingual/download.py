import requests,hashlib,pathlib,concurrent.futures,json,os
models=[('facebook/mms-tts-ben','mms-ben',['config.json','model.safetensors','special_tokens_map.json','tokenizer_config.json','vocab.json']),('Systran/faster-whisper-small','whisper-small',['config.json','model.bin','tokenizer.json','vocabulary.txt']),('facebook/mms-tts-hin','mms-hin',['config.json','model.safetensors','special_tokens_map.json','tokenizer_config.json','vocab.json']),('gradium/phonon-40m-hi','phonon-hi',['config.json','default-voice.safetensors','model.q8.gguf','tokenizer.model','tokenizer.json']),('gradium/phonon-40m-multilingual','phonon-multi',['config.json','default-voice.safetensors','model.q8.gguf','tokenizer.model','tokenizer.json'])]
def acquire(job):
 repo,dest,files=job
 try:
  p=pathlib.Path('models')/dest;p.mkdir(parents=True,exist_ok=True)
  meta=requests.get('https://huggingface.co/api/models/'+repo,timeout=30);meta.raise_for_status();rev=meta.json()['sha'];tree=requests.get(f'https://huggingface.co/api/models/{repo}/tree/{rev}',timeout=30);tree.raise_for_status();entries={x['path']:x for x in tree.json()};
  for name in files:
   i=entries[name];sha=i.get('lfs',{}).get('oid');size=i['size'];out=p/name
   if not out.exists() or out.stat().st_size!=size:
    with requests.get(f'https://huggingface.co/{repo}/resolve/{rev}/{name}',stream=True,timeout=(30,90)) as r:
     if r.status_code in (401,403):print('GATED',repo,r.status_code,flush=True);return
     r.raise_for_status()
     with out.with_suffix(out.suffix+'.part').open('wb') as f:
      for chunk in r.iter_content(1024*1024):f.write(chunk)
     out.with_suffix(out.suffix+'.part').rename(out)
   assert out.stat().st_size==size
   actual=hashlib.file_digest(out.open('rb'),'sha256').hexdigest();assert sha is None or sha==actual
   print('VERIFIED',repo,rev,name,size,actual,flush=True)
  (p/'verified.json').write_text(json.dumps({'repo':repo,'revision':rev,'files':files}))
 except Exception as e: print('ERROR',repo,repr(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(acquire,models))
