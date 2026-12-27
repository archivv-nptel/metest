import requests,pathlib,json,hashlib,os,sys,time
D=pathlib.Path(__file__).parent
for kind,filenames in [('dataset',['test.jsonl']),('mythos',['README.md','Forschungsbericht_Weight-Space-Programming_Mythos.pdf','Mythos-WSP-Qwen3.5-0.8B-bf16.gguf']),('base',['config.json','model.safetensors-00001-of-00001.safetensors','model.safetensors.index.json','tokenizer.json','tokenizer_config.json','vocab.json'])]:
 p=json.loads((D/(kind+'-meta.json')).read_text());repo={'dataset':'datasets/HuggingFaceH4/MATH-500','mythos':'keyvan-ai/Mythos-WSP-Qwen3.5-0.8B','base':'Qwen/Qwen3.5-0.8B'}[kind];O=D/kind;O.mkdir(exist_ok=True)
 if len(sys.argv)>1 and kind not in sys.argv[1:]:continue
 files={x['rfilename']:x for x in p['siblings']}
 for name in filenames:
  file=O/name;v=files[name];h=hashlib.sha256();part=O/(name+'.part');t=time.perf_counter();n=0
  if file.exists() and file.stat().st_size==v['size']:
   with file.open('rb') as f:
    for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
   if not v.get('lfs') or h.hexdigest()==v['lfs']['sha256']:print('VERIFIED cached',name,h.hexdigest(),flush=True);continue
  h=hashlib.sha256();step=256*1024**2
  with requests.get(f'https://huggingface.co/{repo}/resolve/{p["sha"]}/{name}?download=true',stream=True,timeout=(90,180)) as r:
   r.raise_for_status()
   with part.open('wb') as f:
    for b in r.iter_content(8*1024**2):
     if not b:continue
     f.write(b);h.update(b);n+=len(b)
     if n>=step:print('progress',name,n,v['size'],round(time.perf_counter()-t,1),flush=True);step+=256*1024**2
    f.flush();os.fsync(f.fileno())
  assert n==v['size'];assert not v.get('lfs') or h.hexdigest()==v['lfs']['sha256'];part.rename(file);print('VERIFIED',kind,name,n,h.hexdigest(),flush=True)
