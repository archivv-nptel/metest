import json,urllib.request,hashlib,pathlib,time,tarfile,sys,concurrent.futures,os,threading
D=pathlib.Path(__file__).resolve().parent;W=D.parent/'major-tts-models';T=pathlib.Path('/tmp/major-tts');W.mkdir(exist_ok=True);T.mkdir(exist_ok=True)
base='https://huggingface.co/audio-cpp/audio.cpp-gguf/resolve/b0cc520b36ebcf0434a97184224a670677379895/'
models={'omni':(base+'OmniVoice-GGUF/omnivoice-q8_0.gguf',1350296096,'0e5a721edd1b08d9067ef66f40ded609a6b14f5a8445c703f9869736cabd350a'),'ming':('https://huggingface.co/audio-cpp/Ming-3.0-TTS-0.5B-GGUF/resolve/2eb8d37c7f10672e69c8aa33091baa04c461b66c/ming-3.0-tts-0.5b-q8_0.gguf',1742280896,'fcf2aa25e8e9cf2065a936e506581735c64d6255fb7869f09fbb61a2dde09aa1'),'qwen06':(base+'Qwen3-TTS-12Hz-0.6B-Base-GGUF/qwen3-tts-12hz-0.6b-base-q8_0.gguf',1991217728,'c7d0e6c9485a25ae1f6a4c0796f0023230a0051c44cbd2bd05d73770f2cce637'),'qwen17':(base+'Qwen3-TTS-12Hz-1.7B-Base-GGUF/qwen3-tts-12hz-1.7b-base-q8_0_v2.gguf',2695186240,'92641a8022d521efd79a5db45e952589b3f2b781680f9accc4c')}
models['qwen17']=(models['qwen17'][0],2695186240,'92641a8022d521efd79a5db45e952589b3f2b781680f9abfcf26f075d37b86c6')
models['breeze']=('https://huggingface.co/HoppouAI/Breeze-TTS-2.cpp/resolve/e4fae6493ffb8bbeacc402d1b36f18dfa18fc8d5/breeze-tts-2-q4_k.gguf',2538909376,'483418fbbb438f5f1c08dbe2b017e42db0f1d126765cd3f772d8622a30a4915c')
runtime=('https://github.com/0xShug0/audio.cpp/releases/download/v0.9.9/audio-v0.9.9-bin-ubuntu-x64-cpu-portable.tar.gz',81688095,'a5bd44b4b24f59fd2ad04f9ae9910c53ed6212cfda90ccdf045bad4fc2ad388f')
def download(m,dest,workers=4):
 url,n,sha=m;dest=pathlib.Path(dest);dest.mkdir(exist_ok=True,parents=True);p=dest/url.rsplit('/',1)[-1];part=p.with_suffix(p.suffix+'.part');t=time.monotonic()
 if p.is_file():
  with p.open('rb') as f:assert p.stat().st_size==n and hashlib.file_digest(f,'sha256').hexdigest()==sha
  print('EXISTING VERIFIED',p,flush=True);return p
 if len(sha)!=64:
  # Re-verify the exact LFS hash and size from publisher API for this proper path.
  path=url.split('/resolve/')[1].split('/',1)[1];rev=url.split('/resolve/')[1].split('/',1)[0];repo=url.split('huggingface.co/')[1].split('/resolve/')[0];folder=path.rsplit('/',1)[0]
  with urllib.request.urlopen(f'https://huggingface.co/api/models/{repo}/tree/{rev}/{folder}?recursive=true&expand=true',timeout=45) as r:rows=json.load(r)
  entry=next(x for x in rows if x['path']==path);assert entry['size']==n;sha=entry['lfs']['oid']
 if n>300_000_000:
  # HEAD/Range confirmation; only read one byte; reject non-range servers and fall back to a single verified stream.
  try:
   q=urllib.request.Request(url,headers={'Range':'bytes=0-0'});r=urllib.request.urlopen(q,timeout=90);assert r.status==206 and r.headers.get('Content-Range')==f'bytes 0-0/{n}';r.close()
   # allocate only requested file size. Exact range and output checks prevent overrun.
   fd=os.open(part,os.O_CREAT|os.O_WRONLY|os.O_TRUNC,0o600);os.ftruncate(fd,n)
   def range_get(idx):
    lo=n*idx//workers;hi=n*(idx+1)//workers-1;offset=lo
    q=urllib.request.Request(url,headers={'Range':f'bytes={lo}-{hi}'})
    with urllib.request.urlopen(q,timeout=120) as r:
     assert r.status==206 and r.headers.get('Content-Range')==f'bytes {lo}-{hi}/{n}',r.headers.get('Content-Range')
     while b:=r.read(1024*1024):
      assert offset+len(b)<=hi+1;os.pwrite(fd,b,offset);offset+=len(b)
    assert offset==hi+1;print('range done',p.name,idx,flush=True)
   try:
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as x:list(x.map(range_get,range(workers)))
   finally:os.close(fd)
  except Exception as e:
   print('Range not available; sequential download',repr(e),flush=True)
   with urllib.request.urlopen(url,timeout=120) as r,part.open('wb') as f:
    while b:=r.read(1024*1024):f.write(b)
 else:
  with urllib.request.urlopen(url,timeout=120) as r,part.open('wb') as f:
   while b:=r.read(1024*1024):f.write(b)
 with part.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
 assert part.stat().st_size==n and actual==sha,(part,actual,sha,part.stat().st_size,n)
 part.rename(p);print('VERIFIED',p.name,n,sha,round(time.monotonic()-t,2),flush=True);return p
def get_runtime():
 p=download(runtime,W);r=T/'runtime-portable';r.mkdir(exist_ok=True)
 with tarfile.open(p) as f:f.extractall(r,filter='data')
 print('CPU runtime extracted',flush=True)
if __name__=='__main__':
 key=sys.argv[1]
 if key=='runtime':get_runtime()
 else:download(models[key],W,workers=4)
