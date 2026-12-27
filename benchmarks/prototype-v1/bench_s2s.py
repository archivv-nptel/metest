import argparse,asyncio,json, pathlib, time,csv,os, resource
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from server import args,engines
from s2s_studio.vad import VAD
from s2s_studio.pipeline import Pipeline
from s2s_studio.text_normalizer import normalize

CASES={1:'Hey can you tell me what you do?',2:'What does zero point zero zero three millimeters mean and what is the ninety-ninth item?',3:'Tell me a long, scary story about an empty station at midnight.',4:'What was the exact measurement I mentioned earlier?',5:'Stop the story and tell me a quick joke instead.'}
ROOT=pathlib.Path(__file__).resolve().parent
async def run(a):
 out=ROOT/'evidence'/a.profile;out.mkdir(exist_ok=True)
 t=time.perf_counter(); stt,llm,tts=engines(a); print('ENGINES LOAD',time.perf_counter()-t,flush=True)
 inputs={};refs={}
 # Generate only genuine test fixture speech, using a different catalog voice from assistant.
 for i,ref in CASES.items():
  p=ROOT/'evidence'/f'user-{i}.wav'
  if not p.exists():
   import threading
   audio=np.concatenate(list(tts.stream(ref,'Zoey',threading.Event())))
   sf.write(p,audio,tts.sample_rate,subtype='PCM_16')
  x,sr=sf.read(p,dtype='float32');inputs[i]=resample_poly(x,16000,sr) if sr!=16000 else x
  print('INPUT',i,len(inputs[i])/16000,flush=True)
  # Validate fixture endpoint count before spending compute on conversation. Fail honestly.
  fv=VAD();fa=np.concatenate([np.zeros(3200,np.float32),inputs[i],np.zeros(12800,np.float32)])
  events=[]
  for off in range(0,len(fa),512):
   z=fa[off:off+512];events.extend(fv.push(np.pad(z,(0,512-len(z)))))
  n=sum(e[0]=='end' for e in events)
  print('FIXTURE_VAD',i,n,flush=True)
  if n!=1:raise RuntimeError(f'Fixture {i} had {n} endpoints, not one')
 # actual emit times; simulate jitter-buffer playback scheduling without pretending device latency.
 packets={};starts={};ends={};cutoffs={};turnmap={};metric_rows={};first_events={};interrupt_times={}
 async def emit(e):
  i=e.get('turn_id');kind=e['type'];now=time.perf_counter()
  if kind=='pcm':
   pcm=e['pcm'].copy()
   when=max(ends.get(i,0),now+.04)
   starts.setdefault(i,when);ends[i]=when+len(pcm)/tts.sample_rate
   packets.setdefault(i,[]).append((when,pcm,now));first_events.setdefault(i,asyncio.Event()).set()
  elif kind=='interrupt':
   if i not in cutoffs:cutoffs[i]=now
   interrupt_times.setdefault(i,now)
  elif kind=='metrics':
   metric_rows[i]=e['metrics'];print('METRICS',json.dumps(e['metrics']),flush=True)
  elif kind=='transcript': print('TRANSCRIPT',i,e['text'],flush=True)
  elif kind=='reply':print('REPLY',i,e['text'],flush=True)
 pipe=Pipeline(stt,llm,tts,emit);vad=VAD()
 async def inject(case):
  # Prepend 200 ms silence, feed live 32 ms frames, append 800 ms for actual endpoint.
  a=np.concatenate([np.zeros(3200,np.float32),inputs[case],np.zeros(12800,np.float32)])
  before=pipe.seq;last=None;start=time.perf_counter();count=0
  for offset in range(0,len(a),512):
   frame=a[offset:offset+512];frame=np.pad(frame,(0,512-len(frame)));count+=512
   await asyncio.sleep(max(0,start+count/16000-time.perf_counter()))
   for evt,sample,data in vad.push(frame):
    if evt=='start':await pipe.interrupt()
    elif evt=='end':
     eos=time.perf_counter()-(vad.samples-sample)/16000;last=await pipe.start(data,eos);turnmap[last.id]=case
  if pipe.seq!=before+1:raise RuntimeError(f'Expected one VAD endpoint case {case}, got {pipe.seq-before}')
  return last
 async def complete(case):
  turn=await inject(case);await turn.task
  if turn.id in ends:await asyncio.sleep(max(0,ends[turn.id]-time.perf_counter()))
  return turn
 await complete(1);await complete(2)
 third=await inject(3);event=first_events.setdefault(third.id,asyncio.Event())
 await asyncio.wait_for(event.wait(),timeout=120)
 await asyncio.sleep(max(0,starts[third.id]+1.2-time.perf_counter()))
 inj_start=time.perf_counter();fifth=await inject(5);await asyncio.gather(third.task,fifth.task)
 if fifth.id in ends:await asyncio.sleep(max(0,ends[fifth.id]-time.perf_counter()))
 await complete(4)
 # All audio consumed after chronological playback cutoff, no old turn audio accepted after interrupt.
 rows=[];demo=[]
 for turn,case in sorted(turnmap.items()):
  m=metric_rows[turn];m.update(case=case,reference=CASES[case],raw_input_s=len(inputs[case])/16000,profile=a.profile,llm_affinity=str(getattr(llm,'affinity',None)),tts_affinity=str(getattr(tts,'affinity',None)))
  arr=[];cut=cutoffs.get(turn,float('inf'))
  for when,pcm,emitted in packets.get(turn,[]):
   if when>=cut:continue
   n=min(len(pcm),max(0,int((cut-when)*tts.sample_rate))) if cut!=float('inf') else len(pcm)
   if n:arr.append(pcm[:n])
  actual=np.concatenate(arr) if arr else np.zeros(0,np.float32)
  if turn==third.id:
   m['Interrupt_injection_to_clear_ms']=(interrupt_times[turn]-inj_start)*1000 if turn in interrupt_times else None
   m['Old_packets_after_clear']=sum(emitted>=cut for when,pcm,emitted in packets.get(turn,[]))
   m['Discarded_buffered_samples']=sum(len(pcm) for when,pcm,emitted in packets.get(turn,[]))-len(actual)
  output=out/f'assistant-{case}.wav';sf.write(output,actual,tts.sample_rate,subtype='PCM_16')
  demo.extend([resample_poly(inputs[case],3,2),np.zeros(4800),actual,np.zeros(6000)])
  m['assistant_audio_s']=len(actual)/tts.sample_rate;rows.append(m)
 assert len(rows)==5
 sf.write(out/'s2s-conversation-demo.wav',np.concatenate(demo),tts.sample_rate,subtype='PCM_16')
 keys=list(dict.fromkeys(k for row in rows for k in row))
 with (out/'s2s-benchmark.csv').open('w') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
 (out/'results.json').write_text(json.dumps(rows,indent=2))
 print('COMPLETE',a.profile,flush=True);print(json.dumps(rows,indent=2),flush=True)
if __name__=='__main__':
 p=args();p.add_argument('--profile',default='default');a=p.parse_args();asyncio.run(run(a))
