"""One-notebook remaining benchmark preflight and exact Ming last-case run.
No duplicate successful cases, no TPU/world model, no Hugging Face or tokens.
"""
import json,pathlib,requests,hashlib,concurrent.futures,subprocess,sys,time,runpy,traceback,os
out=pathlib.Path('/kaggle/working/remaining_benchmark');out.mkdir(exist_ok=True)
models={
 'GRNEdit-2B Stage-LoRA':('Foxerity/GRNEdit',['debugg/GRNEdit'],['GRNEdit-2B-Stage-LoRA.pth','HBQ_image_video_tokenizer_64dim_M4_20260626.ckpt','UMT5-XXL encoder/tokenizer'],['color/style instruction','object removal','background replacement']),
 'DreamID-V 1.3B':('bytedance/DreamID-V',['XuGuo699/DreamID-V'],['dreamidv.pth','matching Wan2.1 VAE/T5','DWPose'],['frontal fictional adult','head turn','variable lighting']),
 'DirectSwap 1.3B':('Yanan-Wang-cs/DirectSwap',['yananwang-MBZUAI/DirectSwap'],['vace-1.3b-ft/dit.pt + compatible Wan2.1-VACE-1.3B OR joyai-ft/lora.pt + matching JoyAI base'],['fictional adult head/hair','profile','occlusion']),
 'Kiwi-Edit 5B':('showlab/Kiwi-Edit',['linyq/kiwi-edit-5b-reference-only-diffusers','linyq/kiwi-edit-5b-instruct-reference-diffusers'],['reference-trained Diffusers checkpoint','matching text/vision encoder and VAE'],['reference subject','object','background replacement']),
 'LIVoice-Simul 4B':(None,['tencent/LIVoice-Simul-4B'],['full original checkpoint and codec'],['English-Chinese speech translation']),
 'LIVoice-Simul 0.6B':(None,['tencent/LIVoice-Simul-0.6B'],['exact original checkpoint and codec'],['English-Chinese speech translation'])
}
def save(obj,p):
 t=p.with_suffix('.tmp');t.write_text(json.dumps(obj,indent=2,ensure_ascii=False));os.replace(t,p)
def probe(task):
 name,kind,url=task;start=time.monotonic();row={'model':name,'source':kind,'url':url}
 try:
  r=requests.get(url,timeout=(10,25),allow_redirects=False);row['http']=r.status_code
  if r.status_code==200:
   j=r.json()
   if kind=='github_releases':
    row['release_assets']=[x.get('name') for release in j for x in release.get('assets',[])]
   else:
    files=j.get('Data',{}).get('Files',[]) or []
    row['file_count']=len(files);row['tensor_candidates']=[{'path':x.get('Path'),'bytes':x.get('Size'),'sha256':x.get('Sha256')} for x in files if x.get('Type')=='blob' and str(x.get('Path','')).lower().endswith(('.safetensors','.ckpt','.pth','.pt','.bin','.onnx'))]
  elif r.status_code in (301,302,303,307,308):
   row['status']='redirect_not_followed'
 except Exception as e:row['exception_type']=type(e).__name__
 row['elapsed_s']=round(time.monotonic()-start,3)
 return row
gpus=subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,driver_version','--format=csv,noheader,nounits'],text=True).splitlines();print('HARDWARE',gpus,flush=True)
assert len(gpus)==2 and all('Tesla T4' in x for x in gpus)
tasks=[]
for name,(repo,ids,_,_) in models.items():
 if repo:tasks.append((name,'github_releases',f'https://api.github.com/repos/{repo}/releases?per_page=10'))
 for rid in ids:
  for host in ['modelscope.cn','modelscope.ai']:
   tasks.append((name,host,f'https://{host}/api/v1/models/{rid}/repo/files?Revision=master&Recursive=true'))
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for f in concurrent.futures.as_completed([pool.submit(probe,t) for t in tasks]):
  row=f.result();rows.append(row);print('EXACT_SOURCE',json.dumps(row,ensure_ascii=False),flush=True)
  save({'gpus':gpus,'sources':rows},out/'source-probes.json')
summary=[]
for name,(_,_,required,scenarios) in models.items():
 rr=[r for r in rows if r['model']==name]
 candidates=any(r.get('release_assets') or r.get('tensor_candidates') for r in rr)
 summary.append({'model':name,'scenarios':scenarios,'required':required,'status':'CANDIDATES_NEED_EXACT_VALIDATION' if candidates else 'BLOCKED_NO_VERIFIED_ASSETS','actual_inference_outputs':0,'sources':rr})
save({'models':summary,'gpu':gpus,'note':'Source probes are not inference. Missing or unverified checkpoints never replaced with other models.'},out/'remaining-models.json')
print('REMAINING_MODEL_GATES',[(x['model'],x['status']) for x in summary],flush=True)
# Original long case only, after source probes. Failure is recorded without marking model complete.
u='https://raw.githubusercontent.com/archivv-nptel/metest/701bcff99a51e91958b67629cd61623cf3722cdd/ming-tiny-2026-12-31/compatibility-candidate/fresh_final_case.py'
p=pathlib.Path('/tmp/fresh_final_case.py')
try:
 r=requests.get(u,timeout=60,allow_redirects=False);assert r.status_code==200
 assert hashlib.sha256(r.content).hexdigest()=='82b16c8e3d6afdcc63aeea6326f821c30aad9496d7fd73bb080c40e095518310'
 p.write_bytes(r.content)
 try: runpy.run_path(str(p),run_name='__main__')
 except SystemExit as e:
  if e.code not in (0,None):raise
 receipt=pathlib.Path('/kaggle/working/ming_tiny_benchmark/results.json')
 result=json.loads(receipt.read_text());last=[r for r in result if r['id']=='10-long-horror-explainer'][0]
 save({'case':last,'verified_ok_count':sum(r['status']=='ok' for r in result)},out/'ming-final-status.json')
 print('MING_FINAL_STATUS',last['status'],flush=True)
except Exception as e:
 save({'status':'error','exception_type':type(e).__name__,'message':str(e),'traceback':traceback.format_exc()},out/'ming-final-error.json')
 raise
