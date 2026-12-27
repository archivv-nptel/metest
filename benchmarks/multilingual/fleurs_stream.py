import requests, pathlib, tarfile, csv,json,io,concurrent.futures,hashlib
p=pathlib.Path('real');p.mkdir(exist_ok=True)
def go(lang):
 try:
  base=f'https://huggingface.co/datasets/google/fleurs/resolve/main/data/{lang}/'
  r=requests.get(base+'test.tsv',timeout=30);r.raise_for_status()
  records={pathlib.Path(x[1]).name:x for x in csv.reader(io.StringIO(r.text),delimiter='\t') if len(x)>=4}
  out=[]
  with requests.get(base+'audio/test.tar.gz',stream=True,timeout=(30,60)) as r:
   r.raise_for_status()
   with tarfile.open(fileobj=r.raw,mode='r|gz') as tar:
    for m in tar:
     name=pathlib.PurePosixPath(m.name).name
     if not m.isfile() or not name.endswith('.wav') or name not in records:continue
     data=tar.extractfile(m).read();n=f'{lang}-{len(out)}.wav';(p/n).write_bytes(data);row=records[name];out.append({'lang':lang,'file':n,'original_file':name,'text':row[2],'normalized':row[3],'sha256':hashlib.sha256(data).hexdigest(),'source':'google/fleurs official test archive'});print('OK',lang,name,row[2],flush=True)
     if len(out)>=2:break
  (p/(lang+'.json')).write_text(json.dumps(out,ensure_ascii=False))
 except Exception as e:print('ERROR',lang,repr(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(go,['hi_in','bn_in']))
