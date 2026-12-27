import concurrent.futures,hashlib,json,pathlib,subprocess
base='https://huggingface.co/CohereLabs/cohere-transcribe-2.0/resolve/e7a14c47621a0b2f905fe22e42f601ac0e218201/tests/'
rows=json.load(open('fixtures.json'))['samples']
def fetch(x):
 p=pathlib.Path('model/tests')/x['audio'];p.parent.mkdir(parents=True,exist_ok=True)
 subprocess.run(['curl','-fsSL','--retry','2','--max-time','180',base+x['audio'],'-o',str(p)],check=True)
 h=hashlib.sha256(p.read_bytes()).hexdigest(); assert h==x['audio_sha256'],(p,h)
 return (x['language'],x['sample_id'],p.stat().st_size)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for x in pool.map(fetch,rows): print(x,flush=True)
