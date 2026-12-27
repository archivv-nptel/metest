import sys,pathlib,json,requests,hashlib,time,os
D=pathlib.Path(__file__).parent;kind=sys.argv[1];assert kind in ('zero','2b');name='hibiki-zero-3b-pytorch-bf16' if kind=='zero' else 'hibiki-2b-pytorch-bf16';M=D/name;M.mkdir(exist_ok=True);j=json.loads((D/f'kyutai--{name}.json').read_text());files={x['rfilename']:x for x in j['siblings']};base='https://huggingface.co/kyutai/'+name+'/resolve/'+j['sha']+'/'
for fname in ['config.json',next(k for k in files if k.startswith('tokenizer_')),next(k for k in files if k.startswith('mimi-')),next(k for k in files if k.startswith('hibiki-'))]:
 v=files[fname];p=M/fname;part=M/(fname+'.part');h=hashlib.sha256();t=time.perf_counter();n=0;expected=v.get('lfs',{}).get('sha256')
 if p.exists() and p.stat().st_size==v['size']:
  with p.open('rb') as f:
   for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
  if expected is None or h.hexdigest()==expected:print('ALREADY VERIFIED',fname,p.stat().st_size,h.hexdigest(),flush=True);continue
 h=hashlib.sha256()
 if part.is_file():
  with part.open('rb') as f:
   for b in iter(lambda:f.read(8*1024**2),b''):h.update(b);n+=len(b)
 headers={'Range':f'bytes={n}-'} if n else {};limit=n+256*1024**2
 with requests.get(base+fname+'?download=true',headers=headers,stream=True,timeout=(90,180)) as r:
  r.raise_for_status()
  if n and (r.status_code!=206 or not r.headers.get('Content-Range','').startswith(f'bytes {n}-')):n=0;h=hashlib.sha256();limit=256*1024**2
  with part.open('ab' if n else 'wb') as f:
   for b in r.iter_content(8*1024**2):
    if not b:continue
    f.write(b);h.update(b);n+=len(b)
    if n>=limit:print(fname,n,'/',v['size'],round(time.perf_counter()-t,1),flush=True);limit+=256*1024**2
   f.flush();os.fsync(f.fileno())
 assert n==v['size'] and (expected is None or h.hexdigest()==expected),(fname,n,h.hexdigest());part.rename(p);print('VERIFIED',fname,n,h.hexdigest(),time.perf_counter()-t,flush=True)
