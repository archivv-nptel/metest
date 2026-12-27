import pathlib,json,requests,hashlib,os,sys,time
D=pathlib.Path(__file__).parent;O=pathlib.Path(os.environ.get('STREAM_SOURCE_DIR',str(D/'models'/'streaming')));O.mkdir(parents=True,exist_ok=True);meta=json.loads((D/'metadata'/'streaming-official.json').read_text());files={r['rfilename']:r for r in meta['siblings']};base='https://huggingface.co/facebook/seamless-streaming/resolve/'+meta['sha']+'/'
for name in sys.argv[1:]:
 v=files[name];p=O/name;part=O/(name+'.part');h=hashlib.sha256();t=time.perf_counter();n=0
 if p.is_file() and p.stat().st_size==v['size']:
  with p.open('rb') as f:
   for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
  if h.hexdigest()==v['lfs']['sha256']:print('ALREADY VERIFIED',name,flush=True);continue
 h=hashlib.sha256();limit=256*1024**2
 with requests.get(base+name+'?download=true',stream=True,timeout=(90,180)) as r:
  r.raise_for_status()
  with part.open('wb') as f:
   for b in r.iter_content(8*1024**2):
    if not b:continue
    f.write(b);h.update(b);n+=len(b)
    if n>=limit:print(name,n,'/',v['size'],round(time.perf_counter()-t,1),flush=True);limit+=256*1024**2
   f.flush();os.fsync(f.fileno())
 assert n==v['size'] and h.hexdigest()==v['lfs']['sha256'],(name,n,h.hexdigest());part.rename(p);print('VERIFIED',name,n,h.hexdigest(),time.perf_counter()-t,flush=True)
