import json,os,urllib.request,hashlib,time,concurrent.futures
from pathlib import Path
root=Path('/tmp/compact-tts')
def fetch(repo,rev,x,dest):
 p=dest/x['path'];p.parent.mkdir(parents=True,exist_ok=True)
 t=time.monotonic();h=hashlib.sha256();n=0
 if p.is_file() and p.stat().st_size==x['size']:
  return
 with urllib.request.urlopen(f'https://huggingface.co/{repo}/resolve/{rev}/{x["path"]}',timeout=90) as r,p.with_suffix(p.suffix+'.part').open('wb') as f:
  while b:=r.read(1024*1024): f.write(b);h.update(b);n+=len(b)
 assert n==x['size'],(x,n)
 if x.get('lfs'):assert h.hexdigest()==x['lfs']['oid'],x
 p.with_suffix(p.suffix+'.part').rename(p);print('verified',repo,x['path'],n,h.hexdigest(),round(time.monotonic()-t,2),flush=True)
def fetch_model(name,pred):
 m=json.loads((root/(name+'.json')).read_text());dest=root/'models'/name
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  list(ex.map(lambda x:fetch(m['id'],m['sha'],x,dest),[x for x in m['items'] if x.get('type')=='file' and pred(x['path'])]))
if __name__=='__main__':fetch_model('tiny-voca',lambda s:s=='tiny-voca.pt' or s=='config.json' or s.startswith('phonemizer/'))
