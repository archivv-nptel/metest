import requests,hashlib,pathlib,concurrent.futures,json,time
root=pathlib.Path('.')
def get(repo, path, directory, expected=None):
 meta=requests.get(f'https://huggingface.co/api/models/{repo}',timeout=30);meta.raise_for_status(); rev=meta.json()['sha']
 tree=requests.get(f'https://huggingface.co/api/models/{repo}/tree/{rev}',params={'recursive':'true'},timeout=30);tree.raise_for_status();item=next(i for i in tree.json() if i['path']==path)
 sha=item.get('lfs',{}).get('oid');size=item['size'];p=root/directory/path;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists() and p.stat().st_size==size and hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==sha:return
 print('START',repo,rev,path,size,sha,flush=True)
 t=time.perf_counter()
 with requests.get(f'https://huggingface.co/{repo}/resolve/{rev}/{path}',stream=True,timeout=(30,90)) as r:
  r.raise_for_status()
  with p.with_suffix(p.suffix+'.partial').open('wb') as f:
   for c in r.iter_content(1024*1024):f.write(c)
 tmp=p.with_suffix(p.suffix+'.partial')
 assert tmp.stat().st_size==size
 assert hashlib.file_digest(tmp.open('rb'),'sha256').hexdigest()==sha
 tmp.rename(p);print('VERIFIED',path,size,sha,time.perf_counter()-t,flush=True)
jobs=[('LiquidAI/LFM3-1.7B-GGUF','LFM3-1.7B-Q4_K_M.gguf','models/llm')]+[('onnx-community/cohere-transcribe-2.0-nano-ONNX','onnx/'+p,'models/nano-onnx') for p in ['encoder_model_q4.onnx','encoder_model_q4.onnx_data','decoder_model_merged_q4.onnx','decoder_model_merged_q4.onnx_data']]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:
 for f in [e.submit(get,*job) for job in jobs]:
  try:f.result()
  except Exception as ex:print('ERROR',repr(ex),flush=True)
