# One individual Kaggle cell: exact final case recovery, no other test or TPU.
import os, pathlib, json, hashlib, subprocess, time
from concurrent.futures import ThreadPoolExecutor
root=pathlib.Path('/kaggle/working')
b=root/'ming_tiny_benchmark'; source=root/'ming-tiny-source'; weights=root/'ming_tiny_weights'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def streaming_sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for x in iter(lambda:f.read(8*1024**2),b''):h.update(x)
    return h.hexdigest()
assert sha(b/'results-v1.json')=='2fe71f27a3d6c22454ab147ea762842460b695edb0ca2d196e90b5c115d7f7b1'
rows=json.loads((b/'results.json').read_text())
assert len(rows)==22
good=[x for x in rows if x['status']=='ok']
assert all(sha(b/r['file'])==r['sha256'] for r in good)
if len(good)==22:
    print('ALREADY_COMPLETE_ALL_22; no inference',flush=True)
else:
    assert sha(b/'results.json')=='29080cb53ae7728476787166ae7d39ac26d7c8101a665d8e50974f4ea0638aae'
    assert len(good)==21 and [x['id'] for x in rows if x['status']!='ok']==['10-long-horror-explainer']
    assert sha(b/'run_benchmark_device_guard.py')=='0f480acb342dce658ba04f8892d9b82133bf56f98187a2134f0aa513a4461657'
    assert sha(b/'reference_kda_device_guard.py')=='cb523fcdeed52dda60bdbdd11dfd71e397da5667fa9de84f7cb1ccae90700df1'
    assert sha(b/'publisher-layer-device-guard.json')=='c7c99fa371a7787777c0d85529e5f9be92faab04c52692ddf629e87258527d66'
    assert subprocess.run(['pgrep','-f','^/tmp/ming-tiny-env/bin/python -u /kaggle/working/ming_tiny_benchmark/run_benchmark_device_guard'],stdout=subprocess.DEVNULL).returncode==1
    status=subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used','--format=csv,noheader,nounits'],text=True).strip().splitlines()
    assert len(status)==2 and all('Tesla T4' in x and int(x.split(',')[-1].strip())<1000 for x in status),status
    print('DUAL T4 RECOVERY',status,'21 original WAVs verified',flush=True)
    p=root/'ming_tiny_receipts'/'final-receipt.json';assert sha(p)=='8d5b77d6e0f08d61cc0157b6cb66bf613b7165164f3967b5f25d4d6e7314c7b5'
    rec=json.loads(p.read_text());assert rec['files_verified']==67 and rec['total_bytes']==18006965456
    prefix=['ming_tiny','frontend','data/voice_presets','fm','audio_tokenizer']
    extra=['requirements-tiny.txt','tts_tasks.py','prompt_contract.py','spkemb_extractor.py','infer_tiny.py','LICENSE','LEGAL.md']
    sf=[p for folder in prefix for p in (source/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.pyc')]+[source/fn for fn in extra]
    sh={str(p.relative_to(source)):sha(p) for p in sf}
    assert len(sh)==79 and hashlib.sha256(json.dumps(sh,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='81e9f48fa8dfd5ab362ac8f393f6d4816ef95899cc883eb1631b8a016d62115b'
    # Verify one file at a time using bounded native reads, avoiding parallel
    # access to restored storage. Log each exact file and persist a receipt.
    # Every new attempt rehashes the official files; prior receipts only diagnose.
    progress=b/'final-case-weight-verification.json'
    attempts=[]
    def durable_progress():
        tmp=progress.with_suffix('.tmp')
        with tmp.open('w') as f:
            json.dump({'manifest_sha256':sha(root/'ming_tiny_receipts'/'final-receipt.json'),'files':attempts},f,indent=2)
            f.flush();os.fsync(f.fileno())
        os.replace(tmp,progress)
    started=time.monotonic()
    for i,x in enumerate(rec['files'],1):
        p=weights/x['path'];assert p.is_file() and p.stat().st_size==x['bytes'],x['path']
        start=time.monotonic()
        print('VERIFY FILE START',i,'/67',x['path'],x['bytes'],flush=True)
        try:
            result=subprocess.run(['sha256sum','--',str(p)],check=True,capture_output=True,text=True,timeout=300)
            digest=result.stdout.split()[0]
            assert digest==x['sha256'],x['path']
        except Exception as exc:
            attempts.append({'path':x['path'],'status':'error','type':type(exc).__name__,'seconds':time.monotonic()-start})
            durable_progress();raise
        attempts.append({'path':x['path'],'status':'verified','sha256':digest,'bytes':x['bytes'],'seconds':time.monotonic()-start})
        durable_progress()
        print('RECOVERY HASH',i,'/67',x['path'],round(time.monotonic()-start,2),'seconds',flush=True)
    assert len(attempts)==67 and sum(a['bytes'] for a in attempts)==rec['total_bytes']
    print('RECOVERY HASH ALL 67 VERIFIED',round(time.monotonic()-started,2),'seconds',flush=True)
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
    print('RETRY_ONLY 10-long-horror-explainer',flush=True)
    subprocess.run([py,'-u',str(b/'run_benchmark_device_guard.py')],env=env,check=True,timeout=21600)
    after=json.loads((b/'results.json').read_text())
    assert all(x in after for x in good)
    print('FINAL_CASE_RECEIPT',[(x['id'],x['status'],x.get('duration_s'),x.get('message')) for x in after if x['id']=='10-long-horror-explainer'],flush=True)
