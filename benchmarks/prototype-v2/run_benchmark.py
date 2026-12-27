"""Real measured comparison; local public GGUF weights, no external inference."""
import os,sys,time,json,subprocess,contextlib,threading,resource,statistics,asyncio
from pathlib import Path
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',OMP_NUM_THREADS='4',RAYON_NUM_THREADS='3')
import httpx,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from math import gcd
from s2s_studio.llm_client import ServerLLM
from s2s_studio.language_router import make_router
from s2s_studio.pipeline import Pipeline
from s2s_studio.chunker import ClauseChunker
HERE=Path(__file__).resolve().parent;STUDIO=HERE.parents[1];ROOT=HERE.parents[2];OUT=HERE/'evidence';OUT.mkdir(exist_ok=True)
MODEL=HERE.parent/'models/mythos-wsp/Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf'
BASE=STUDIO/'multilingual/models/qwen-0.8b/Qwen3.5-0.8B-Q4_K_M.gguf'
LFM=STUDIO/'models/llm/LFM3-1.7B-Q4_K_M.gguf'
BIN=HERE.parent/'runtime/llama-b13712/llama-server'
PORT=8081
EN=['Hey can you tell me what you do?','What does zero point zero zero three millimeters mean and what is the ninety-ninth item?','Tell me a long, scary story about an empty station at midnight.','Stop the story and tell me a quick joke instead.','What was the exact measurement I mentioned earlier?']
ML={
'hi':['नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।','समझाइए कि बारिश कैसे होती है।','मेरा नाम और पसंदीदा रंग क्या था?'],
'bn':['নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।','বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।','আমার নাম আর প্রিয় রং কী ছিল?'],
'es':['Hola, me llamo Ana y mi color favorito es el azul.','Explícame cómo se forma la lluvia.','¿Cuál era mi nombre y mi color favorito?'],
'fr':['Bonjour, je m’appelle Camille et ma couleur préférée est le bleu.','Explique-moi comment se forme la pluie.','Quel était mon prénom et ma couleur préférée ?']}
def emit(row):
 print(json.dumps(row,ensure_ascii=False),flush=True)
 with (OUT/'benchmark.jsonl').open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
def rss(pid):
 try:return int(next(x.split()[1] for x in Path(f'/proc/{pid}/status').read_text().splitlines() if x.startswith('VmRSS:')))/1024
 except (OSError,StopIteration):return None
@contextlib.contextmanager
def server(model,name):
 cpus=sorted(os.sched_getaffinity(0));mask=','.join(map(str,cpus[:4]))
 cmd=['taskset','-c',mask,str(BIN),'-m',str(model),'--host','127.0.0.1','--port',str(PORT),'-c','4096','-t','4','-tb','4','-np','1','--cache-reuse','256','--cache-ram','512','--checkpoint-min-step','64','--jinja','--offline','--no-webui','--no-ui-mcp-proxy','--log-verbosity','4']
 with (OUT/f'{name}-server.log').open('w') as log:
  t=time.perf_counter();p=subprocess.Popen(cmd,stdout=log,stderr=subprocess.STDOUT)
  try:
   with httpx.Client(trust_env=False,timeout=1) as c:
    for i in range(180):
     if p.poll() is not None:raise RuntimeError(f'server exit {p.returncode}; inspect {name} log')
     try:
      if c.get(f'http://127.0.0.1:{PORT}/health').status_code==200:break
     except httpx.HTTPError:pass
     time.sleep(.5)
    else:raise TimeoutError('server startup')
   emit(dict(stage='server_load',model=name,ms=(time.perf_counter()-t)*1000,server_rss_mib=rss(p.pid)))
   yield p
  finally:
   p.terminate()
   try:p.wait(timeout=12)
   except subprocess.TimeoutExpired:p.kill();p.wait()
def texttest(name,p):
 llm=ServerLLM(PORT);warm=llm.warm();emit(dict(stage='warm',model=name,ms=warm))
 for lang,cases in {'en':EN,**ML}.items():
  llm.lang=lang;history=[]
  for i,text in enumerate(cases,1):
   chunk=ClauseChunker();start=time.perf_counter();parts=[];first=None;stop=threading.Event();first_chunk=None
   it=llm.generate(history,text,stop,max_tokens=128 if lang=='en' else 96)
   for part in it:
    parts.append(part)
    if first is None:first=(time.perf_counter()-start)*1000
    for s in chunk.feed(part):
     if first_chunk is None:first_chunk=(time.perf_counter()-start)*1000
   rem=chunk.finish()
   if first_chunk is None and rem:first_chunk=(time.perf_counter()-start)*1000
   response=''.join(parts).strip();history.extend([{'role':'user','content':text},{'role':'assistant','content':response}])
   emit(dict(stage='text',model=name,lang=lang,case=i,ref=text,reply=response,first_ms=first,first_chunk_ms=first_chunk,total_ms=(time.perf_counter()-start)*1000,server_rss_mib=rss(p.pid),details=llm.last))
 # Controlled reasoning mode A/B with same exact prompt, not indefinite.
 llm.lang='en'
 for thinking in (False,True):
  ref='If a rectangle has perimeter 30 cm and length 8 cm, what is its area? Give the numeric answer.'
  t=time.perf_counter();reply=''.join(llm.generate([],ref,threading.Event(),max_tokens=384 if thinking else 96,thinking=thinking))
  emit(dict(stage='reasoning_toggle',model=name,thinking=thinking,ref=ref,reply=reply,total_ms=(time.perf_counter()-t)*1000,details=llm.last))
 llm.close()
async def audio_multilingual(p):
 router=make_router(ROOT/'asr-benchmark',STUDIO/'multilingual/models',threads=6);llm=ServerLLM(PORT);llm.warm()
 from s2s_studio.text_normalizer import normalize
 for lang,cases in ML.items():
  t=time.perf_counter();router.switch(lang);llm.lang=lang
  emit(dict(stage='switch',lang=lang,ms=(time.perf_counter()-t)*1000,server_rss_mib=rss(p.pid),python_rss_mib=rss(os.getpid())))
  packets={};metrics={};demo=[]
  async def callback(e):
   i=e.get('turn_id')
   if e['type']=='pcm':packets.setdefault(i,[]).append(e['pcm'].copy())
   elif e['type']=='metrics':metrics[i]=e['metrics']
  pipe=Pipeline(router.stt_engine,llm,router.tts_engine,callback);pipe.lang=lang
  for i,ref in enumerate(cases,1):
   path=STUDIO/'multilingual/evidence'/f'{lang}-{i}-input.wav';x,sr=sf.read(path,dtype='float32');g=gcd(sr,16000);a=resample_poly(x,16000//g,sr//g)
   turn=await pipe.start(a);await asyncio.wait_for(turn.task,180);row=metrics[turn.id];pcm=np.concatenate(packets[turn.id]) if packets.get(turn.id) else np.array([],dtype=np.float32)
   if len(pcm):
    assert np.isfinite(pcm).all() and np.max(np.abs(pcm))>1e-6
    sf.write(OUT/f'{lang}-{i}-out.wav',pcm,24000)
   sf.write(OUT/f'{lang}-{i}-in.wav',a,16000)
   demo.extend([resample_poly(a,3,2),np.zeros(4800),pcm,np.zeros(6000)])
   row.update(stage='audio',lang=lang,case=i,ref=ref,server_rss_mib=rss(p.pid),python_rss_mib=rss(os.getpid()),assistant_audio_s=len(pcm)/24000)
   emit(row)
  await pipe.close();del pipe
  sf.write(OUT/f'conversation-{lang}.wav',np.concatenate(demo),24000)
 llm.close()
def english_audio(p):
 import shutil
 for i in range(1,6):shutil.copyfile(STUDIO/'evidence'/f'user-{i}.wav',OUT/f'user-{i}.wav')
 proc=subprocess.run([sys.executable,'-u','bench_s2s.py','--profile','mythos-v2','--llm-backend','server','--llama-port',str(PORT),'--stt-backend','bf16'],cwd=HERE,stdout=(OUT/'english-live.log').open('w'),stderr=subprocess.STDOUT,timeout=300)
 emit(dict(stage='english_live_status',returncode=proc.returncode,server_rss_mib=rss(p.pid)))
 if proc.returncode:print('English live benchmark failed; inspect log',flush=True)
def main():
 modes=sys.argv[1:] or ['base','mythos']
 for name,model in [('base',BASE),('mythos',MODEL),('lfm',LFM)]:
  if name not in modes:continue
  with server(model,name) as p:
   texttest(name,p)
   if name=='mythos':
    english_audio(p);asyncio.run(audio_multilingual(p))
if __name__=='__main__':main()
