import os,pathlib,json,time,resource,hashlib,gc,subprocess,wave
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
import torch,numpy as np,soundfile as sf
from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
D=pathlib.Path(__file__).parent; O=D/'results'/'v2-bengali-long'; O.mkdir(exist_ok=True,parents=True); M=D/'models'/'seamless-bf16'; L=O/'results.jsonl'; P=D/'previous'/'evidence'; prev=json.loads((P/'source.json').read_text());
comparison=json.loads((D/'results/v2-voices/readback.jsonl').read_text().splitlines()[0]); scores={}
for x in map(json.loads,(D/'results/v2-voices/readback.jsonl').read_text().splitlines()):
 if x['target']=='ben':
  z=scores.setdefault(x['speaker_id'],[0,0]);z[0]+=x['edits'];z[1]+=x['units']
other=min((k for k in scores if k not in (0,1)),key=lambda k:scores[k][0]/max(1,scores[k][1])); speakers=[1,other];print('Long Bengali voices:',speakers,'short readback scores:',scores,flush=True)
torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42);p=SeamlessM4TProcessor.from_pretrained(M,local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained(M,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval()
rows=[json.loads(x) for x in L.read_text().splitlines()] if L.exists() else [];done={(x['chunk'],x['speaker_id']) for x in rows if x.get('status')=='ok'}
for speaker in speakers:
 for chunk in prev['chunks']:
  if (chunk['chunk'],speaker) in done:continue
  t=time.perf_counter();a,sr=sf.read(P/chunk['audio'],dtype='float32');assert sr==16000
  inputs=p(audio=a,sampling_rate=sr,return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**inputs,tgt_lang='ben',speaker_id=speaker,text_num_beams=1,text_do_sample=False,text_max_new_tokens=180,speech_do_sample=False,return_intermediate_token_ids=True)
  sec=time.perf_counter()-t;txt=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav) and np.isfinite(wav).all() and np.max(np.abs(wav))>1e-6
  name=f'chunk-{chunk["chunk"]}-speaker-{speaker}.wav';sf.write(O/name,wav,sr,subtype='PCM_16');r=dict(chunk=chunk['chunk'],reference=chunk['reference'],source_seconds=chunk['source_seconds'],speaker_id=speaker,status='ok',text=txt,file=name,output_seconds=len(wav)/sr,inference_seconds=sec,unit_sha=hashlib.sha256(y.unit_sequences.detach().cpu().numpy().tobytes()).hexdigest(),sha256=hashlib.sha256((O/name).read_bytes()).hexdigest(),peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
  with L.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
  rows.append(r);print(json.dumps(r,ensure_ascii=False),flush=True);del y,wav;gc.collect()
for speaker in speakers:
 a=sorted((r for r in rows if r['speaker_id']==speaker),key=lambda r:r['chunk']);assert len(a)==len(prev['chunks']);n=O/f'V2-Bengali-speaker-{speaker:03d}-native-long.wav';q=O/f'V2-Bengali-speaker-{speaker:03d}-120s.wav';w=wave.open(str(n),'wb');w.setparams((1,2,16000,0,'NONE','not compressed'))
 for i,r in enumerate(a):
  f=O/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'];x=wave.open(str(f));w.writeframes(x.readframes(x.getnframes()));x.close();
  if i<len(a)-1:w.writeframes(b'\0'*6400)
 w.close();x=wave.open(str(n));d=x.getnframes()/16000;x.close();temp=q.with_suffix('.temp.wav');tempo=d/120
 for i in range(4):
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-i',str(n),'-af',f'atempo={tempo:.12f}','-ar','16000','-ac','1','-c:a','pcm_s16le',str(temp)],check=True)
  x=wave.open(str(temp));length=x.getnframes();b=x.readframes(length);x.close()
  if length<=1920000 and 1920000-length<32000:break
  tempo*=length/1920000*1.001
 assert length<=1920000 and 1920000-length<32000
 w=wave.open(str(q),'wb');w.setparams((1,2,16000,0,'NONE','not compressed'));w.writeframes(b+b'\0'*(2*(1920000-length)));w.close();temp.unlink();print('COMPLETE',speaker,d,sum(r['inference_seconds'] for r in a),q,hashlib.sha256(q.read_bytes()).hexdigest(),flush=True)
