"""Fresh private Kaggle interactive dual-T4 final-case recovery. No TPU, no repeated cases.
Weights in /tmp only, avoiding multi-GB Files-only session uploads.
"""
import os, pathlib, requests, subprocess, json, hashlib, shutil, time, urllib.parse, concurrent.futures, threading
root=pathlib.Path('/kaggle/working')
b=root/'ming_tiny_benchmark'; source=pathlib.Path('/tmp/ming-tiny-source'); weights=pathlib.Path('/tmp/ming_tiny_weights')
b.mkdir(exist_ok=True); weights.mkdir(exist_ok=True)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for v in iter(lambda:f.read(8*1024**2),b''):h.update(v)
    return h.hexdigest()
def exact(url,dest,digest):
    if dest.is_file() and sha(dest)==digest:return
    r=requests.get(url,timeout=(20,60),allow_redirects=False)
    assert r.status_code==200,(url,r.status_code)
    assert hashlib.sha256(r.content).hexdigest()==digest,dest.name
    dest.parent.mkdir(parents=True,exist_ok=True)
    tmp=dest.with_suffix(dest.suffix+'.tmp');tmp.write_bytes(r.content);os.replace(tmp,dest)
gpu=subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used','--format=csv,noheader,nounits'],text=True).splitlines()
assert len(gpu)==2 and all('Tesla T4' in x and int(x.split(',')[-1])<1000 for x in gpu),gpu
print('FRESH DUAL T4',gpu,flush=True)
base='https://raw.githubusercontent.com/archivv-nptel/metest/bb32258a69e1a5760310b752b908977b23c1e180/ming-tiny-2026-12-31/'
expected='29080cb53ae7728476787166ae7d39ac26d7c8101a665d8e50974f4ea0638aae'
if (b/'results.json').exists():
    rows=json.loads((b/'results.json').read_text())
    if len(rows)==22 and all(x['status']=='ok' and sha(b/x['file'])==x['sha256'] for x in rows):
        print('ALREADY_COMPLETE_ALL_22',flush=True);raise SystemExit(0)
    assert sha(b/'results.json')==expected,'Unexpected existing receipt; preserve and inspect'
exact(base+'benchmark/results.json',b/'results.json',expected)
exact(base+'benchmark/results-v1.json',b/'results-v1.json','2fe71f27a3d6c22454ab147ea762842460b695edb0ca2d196e90b5c115d7f7b1')
rows=json.loads((b/'results.json').read_text());good=[x for x in rows if x['status']=='ok']
assert len(good)==21 and [x['id'] for x in rows if x['status']!='ok']==['10-long-horror-explainer']
for x in good: exact(base+'benchmark/'+x['file'],b/x['file'],x['sha256'])
print('PRESERVED EXACT 21 WAVS',flush=True)
for path,filename,digest in [
 ('benchmark/','publisher-layer-device-guard.json','c7c99fa371a7787777c0d85529e5f9be92faab04c52692ddf629e87258527d66'),
 ('compatibility-candidate/','reference_kda_device_guard.py','cb523fcdeed52dda60bdbdd11dfd71e397da5667fa9de84f7cb1ccae90700df1'),
 ('compatibility-candidate/','run_benchmark_device_guard.py','0f480acb342dce658ba04f8892d9b82133bf56f98187a2134f0aa513a4461657'),
 ('','checkpoint-receipt.json','8d5b77d6e0f08d61cc0157b6cb66bf613b7165164f3967b5f25d4d6e7314c7b5')]:
    exact(base+path+filename,b/filename,digest)
rec=json.loads((b/'checkpoint-receipt.json').read_text());assert len(rec['files'])==67 and rec['total_bytes']==18006965456
assert subprocess.run(['pgrep','-f','^/tmp/ming-tiny-env/bin/python -u /kaggle/working/ming_tiny_benchmark/run_final_temp_assets.py'],stdout=subprocess.DEVNULL).returncode==1
if not source.exists():
    subprocess.run(['git','clone','--no-checkout','https://github.com/inclusionAI/Ming-3.0-tts.git',str(source)],check=True,timeout=300)
subprocess.run(['git','-C',str(source),'checkout','--detach','c88c023ea6ccc08fd1e7a1d289cb6246c21deff1'],check=True,timeout=120)
prefix=['ming_tiny','frontend','data/voice_presets','fm','audio_tokenizer']
extra=['requirements-tiny.txt','tts_tasks.py','prompt_contract.py','spkemb_extractor.py','infer_tiny.py','LICENSE','LEGAL.md']
sf=[p for folder in prefix for p in (source/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.pyc')]+[source/fn for fn in extra]
sh={str(p.relative_to(source)):sha(p) for p in sf}
assert len(sh)==79 and hashlib.sha256(json.dumps(sh,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='81e9f48fa8dfd5ab362ac8f393f6d4816ef95899cc883eb1631b8a016d62115b'
print('PINNED PUBLISHER SOURCE VERIFIED 79/79',flush=True)
api='https://modelscope.cn/api/v1/models/inclusionAI/Ming-3.0-tts-tiny/repo'
allowed={'cdn-lfs-cn-1.modelscope.cn','cdn-lfs-ap-1.modelscope.ai'}
assert shutil.disk_usage(weights).free>rec['total_bytes']+4*1024**3
stop=threading.Event(); started=time.monotonic(); deadline=started+7200
def stage(x):
    name=x['path']; total=x['bytes']; dest=weights/name; exp=x['sha256']
    assert dest.resolve().is_relative_to(weights.resolve());dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.exists():
        assert dest.stat().st_size==total and sha(dest)==exp,name
        return name
    part=dest.with_suffix(dest.suffix+'.part');fails=0
    while (n:=part.stat().st_size if part.exists() else 0)<total:
        if stop.is_set() or time.monotonic()>deadline:raise TimeoutError('Staging stopped or time limit')
        end=min(n+64*1024**2-1,total-1);headers={'Range':f'bytes={n}-{end}','Accept-Encoding':'identity'}
        try:
            with requests.Session() as s:
                r=s.get(api,params={'Revision':'master','FilePath':name},headers=headers,stream=True,allow_redirects=False,timeout=(20,60))
                if r.status_code in (301,302,303,307,308):
                    u=r.headers['Location'];r.close();h=urllib.parse.urlsplit(u)
                    assert h.scheme=='https' and h.hostname in allowed and not h.username and not h.password,'Unexpected delivery host'
                    r=s.get(u,headers=headers,stream=True,allow_redirects=False,timeout=(20,60))
                with r:
                    expect=f'bytes {n}-{end}/{total}'
                    if not ((r.status_code==206 and r.headers.get('Content-Range')==expect) or (r.status_code==200 and n==0 and end==total-1 and int(r.headers.get('Content-Length','-1'))==total)):
                        raise RuntimeError(f'Invalid response {r.status_code}')
                    with part.open('ab') as w:
                        done=n;range_deadline=time.monotonic()+300
                        for chunk in r.iter_content(1024**2):
                            if stop.is_set() or time.monotonic()>range_deadline or time.monotonic()>deadline:raise TimeoutError('Range deadline')
                            if chunk:
                                assert done+len(chunk)<=end+1,'Oversized range'
                                w.write(chunk);done+=len(chunk)
                        w.flush();os.fsync(w.fileno())
                    assert done==end+1,'Short range'
            fails=0
            print('ASSET BYTES',name,done,total,round(time.monotonic()-started,1),flush=True)
        except Exception as exc:
            fails=fails+1 if not part.exists() or part.stat().st_size==n else 0
            print('ASSET RETRY',name,type(exc).__name__,fails,flush=True)
            if fails>=3:raise
            time.sleep(min(10,2**fails))
    assert sha(part)==exp,name
    os.replace(part,dest)
    return name
done=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    futures={pool.submit(stage,x):x for x in rec['files']}
    for f in concurrent.futures.as_completed(futures):
        try:done.append(f.result())
        except BaseException:stop.set();raise
        print('EXACT VERIFIED',len(done),'/67',done[-1],flush=True)
        tmp=b/'fresh_temp_asset_progress.tmp';tmp.write_text(json.dumps({'verified':done,'total':67,'weights_in_tmp':True}));os.replace(tmp,b/'fresh_temp_asset_progress.json')
assert len(done)==67
print('ALL 67 OFFICIAL WEIGHTS VERIFIED',flush=True)
py='/tmp/ming-tiny-env/bin/python';venv='/tmp/ming-tiny-env';req=source/'requirements-tiny.txt'
assert sha(req)=='5687de8be6b1c9c02572b07b7d41ab6511e6ee66f6273733ff052d081d8001a7'
env=dict(os.environ,HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_DATASETS_OFFLINE='1',UV_CACHE_DIR='/tmp/ming-uv-cache',UV_PYTHON_INSTALL_DIR='/tmp/ming-uv-python',UV_LINK_MODE='copy',BAILING_KDA_FUSED_RECURRENT='0',PYTHONUNBUFFERED='1')
check='import sys,torch,torchaudio,transformers,triton;from importlib.metadata import version;print(sys.version,torch.__version__,torchaudio.__version__,transformers.__version__,triton.__version__,version("fla-core"));assert sys.version_info[:3]==(3,10,15) and torch.__version__=="2.7.1+cu118" and torchaudio.__version__=="2.7.1+cu118" and transformers.__version__=="4.46.3" and version("fla-core")=="0.4.2" and torch.cuda.device_count()==2'
ready=pathlib.Path(py).is_file() and subprocess.run([py,'-c',check],env=env,timeout=120).returncode==0
if not ready:
    if not pathlib.Path(py).is_file():subprocess.run(['uv','venv','--python','3.10.15',venv],check=True,env=env,timeout=600)
    subprocess.run(['uv','pip','install','--python',py,'--index-url','https://download.pytorch.org/whl/cu118','torch==2.7.1+cu118','torchaudio==2.7.1+cu118'],check=True,env=env,timeout=1200)
    lines=[x.strip() for x in req.read_text().splitlines() if x.strip() and not x.lstrip().startswith(('#','--','torch==','torchaudio=='))]
    remaining=pathlib.Path('/tmp/ming-tiny-pypi-requirements.txt'); remaining.write_text('\n'.join(lines)+'\n')
    constraint=pathlib.Path('/tmp/ming-tiny-torch-constraints.txt'); constraint.write_text('torch==2.7.1+cu118\ntorchaudio==2.7.1+cu118\n')
    subprocess.run(['uv','pip','install','--python',py,'--index-url','https://pypi.org/simple','-r',str(remaining),'-c',str(constraint)],check=True,env=env,timeout=1200)
subprocess.run([py,'-c',check],check=True,env=env,timeout=120)
print('EXACT FINAL CASE RUNTIME READY',flush=True)
assert sha(b/'results.json')=='29080cb53ae7728476787166ae7d39ac26d7c8101a665d8e50974f4ea0638aae'
(b/'results-v2-21.json').write_bytes((b/'results.json').read_bytes())
# Original adapter SHA was checked above. Only change physical asset paths; all model settings, text, seed and split remain exact.
orig=(b/'run_benchmark_device_guard.py').read_text()
for old,new in [('/kaggle/working/ming-tiny-source','/tmp/ming-tiny-source'),('/kaggle/working/ming_tiny_weights','/tmp/ming_tiny_weights')]:
    assert orig.count(old)==1
    orig=orig.replace(old,new)
run=b/'run_final_temp_assets.py';run.write_text(orig)
print('RETRY_ONLY 10-long-horror-explainer',flush=True)
subprocess.run([py,'-u',str(run)],env=env,check=True,timeout=21600)
after=json.loads((b/'results.json').read_text())
assert all(x in after for x in good)
print('FINAL_CASE_RECEIPT',[(x['id'],x['status'],x.get('duration_s'),x.get('message')) for x in after if x['id']=='10-long-horror-explainer'],flush=True)
