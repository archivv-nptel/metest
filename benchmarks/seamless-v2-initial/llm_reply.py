import os,time,json,pathlib,subprocess,threading,sys,httpx
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';R=D.parent
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1')
sys.path.insert(0,str(R/'s2s-studio/v2/app'))
from s2s_studio.llm_client import ServerLLM
from s2s_studio.text_normalizer import normalize
t0=time.perf_counter();rows=json.loads((E/'source-asr.json').read_text());utterance=' '.join(x['raw_asr'] for x in rows)
base=R/'s2s-studio';bin=base/'v2/runtime/llama-b13712/llama-server'
models=[('mythos',base/'v2/models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf'),('lfm',base/'models/llm/LFM3-1.7B-Q4_K_M.gguf')]
out=[]
for name,model in models:
 port=8091;startup=time.perf_counter()
 with (E/f'{name}-llm.log').open('w') as f:
  proc=subprocess.Popen([str(bin),'--offline','--no-webui','--no-ui-mcp-proxy','-m',str(model),'--host','127.0.0.1','--port',str(port),'-c','4096','-t','4','-tb','4','-np','1','--cache-reuse','256','--cache-ram','512','--checkpoint-min-step','64','--jinja'],stdout=f,stderr=subprocess.STDOUT)
  try:
   with httpx.Client(trust_env=False,timeout=2) as c:
    for i in range(180):
     if proc.poll() is not None:raise RuntimeError('server exited')
     try:
      if c.get(f'http://127.0.0.1:{port}/health').status_code==200:break
     except httpx.HTTPError:pass
     time.sleep(.5)
    else:raise RuntimeError('server not healthy')
   load=time.perf_counter()-startup;llm=ServerLLM(port=port,lang='en',sampling='greedy');warm=llm.warm();reply=''.join(llm.generate([],utterance,threading.Event(),max_tokens=128,thinking=False));metrics=llm.last.copy();llm.close()
   r=dict(model=name,load_seconds=load,warm_ms=warm,source='actual Cohere Nano transcript of all 8 source clips',input=utterance,raw_reply=reply,spoken_normalized=normalize(reply,'en'),metrics=metrics);out.append(r);print(json.dumps(r,ensure_ascii=False),flush=True)
  finally:
   proc.terminate()
   try:proc.wait(timeout=10)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
(E/'llm-replies.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
