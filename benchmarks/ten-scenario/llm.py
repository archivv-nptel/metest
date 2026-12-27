from bench import *
import httpx
from s2s_studio.llm_client import ServerLLM
MODELS={'mythos':S/'v2/models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf','base':M/'qwen-0.8b/Qwen3.5-0.8B-Q4_K_M.gguf','lfm':S/'models/llm/LFM3-1.7B-Q4_K_M.gguf'}
def go(model,phase):
 path=MODELS[model];port=8091
 with (D/f'{phase}-{model}-server.log').open('w') as log:
  proc=subprocess.Popen([str(S/'v2/runtime/llama-b13712/llama-server'),'--offline','--no-webui','--no-ui-mcp-proxy','-m',str(path),'--host','127.0.0.1','--port',str(port),'-c','4096','-t','4','-tb','4','-np','1','--cache-reuse','256','--cache-ram','256','--jinja'],stdout=log,stderr=log)
  try:
   start=time.perf_counter()
   with httpx.Client(trust_env=False,timeout=1) as c:
    for _ in range(160):
     if proc.poll() is not None:raise RuntimeError('server exited')
     try:
      if c.get(f'http://127.0.0.1:{port}/health').status_code==200:break
     except httpx.HTTPError:pass
     time.sleep(.5)
    else:raise RuntimeError('server not ready')
   emit(phase,stage='load',model=model,seconds=time.perf_counter()-start)
   asr={r['id']:r for r in records('asr') if r.get('status')=='ok' and r.get('kind')=='primary' and r.get('model')==('omni' if r['lang'] in ('hi','bn') else 'nano')}
   translated={r['id']:r for r in records('translation') if r.get('status')=='ok' and r.get('kind')=='s2st'}
   done={(r.get('model'),r.get('id'),r.get('mode')) for r in records(phase) if r.get('status')=='ok'}
   for c in CASES:
    src=c['lang']; lang='en' if phase=='relay-llm' else src
    if phase=='relay-llm' and src=='en':continue
    client=ServerLLM(port,lang,sampling='greedy')
    for mode in (['relay'] if phase=='relay-llm' else ['actual','reference-control']):
     history=[]
     for i,txt in enumerate(c['turns'],1):
      ident=key(c,i)
      if mode=='reference-control':user=txt
      elif mode=='relay':user=translated[ident]['translation_text']
      else:user=asr[ident]['transcript']
      old=next((r for r in records(phase) if (r.get('model'),r.get('id'),r.get('mode'))==(model,ident,mode) and r.get('status')=='ok'),None)
      if old:
       history.extend([{'role':'user','content':user},{'role':'assistant','content':old['reply']}]);continue
      st=time.perf_counter()
      try:
       reply=''.join(client.generate(history,user,threading.Event(),max_tokens=96,thinking=False)).strip()
       emit(phase,model=model,id=ident,lang=lang,source_lang=src,mode=mode,reference=txt,user_text=user,history=list(history),reply=reply,status='ok' if reply else 'empty',seconds=time.perf_counter()-st,first_text_ms=client.last.get('first_ms'),timings=client.last.get('timings'),usage=client.last.get('usage'))
       history.extend([{'role':'user','content':user},{'role':'assistant','content':reply}])
      except Exception as ex:emit(phase,model=model,id=ident,lang=lang,mode=mode,user_text=user,status='error',error=repr(ex))
    client.close()
  finally:
   proc.terminate()
   try:proc.wait(timeout=10)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
if __name__=='__main__':go(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'llm')
