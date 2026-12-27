import os,pathlib,json,time,resource,hashlib,sys,gc
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
import torch,numpy as np,soundfile as sf
from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
D=pathlib.Path(__file__).parent;I=D/'input';O=D/'results'/'v2';O.mkdir(exist_ok=True,parents=True);M=D/'models'/'seamless-bf16';L=O/'results.jsonl'
def log(row):
 with L.open('a',encoding='utf8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(row,ensure_ascii=False),flush=True)
rows=json.loads((I/'manifest.json').read_text());en=rows[:2];native=rows[2:];torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42)
t=time.perf_counter();p=SeamlessM4TProcessor.from_pretrained(M,local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained(M,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval();codes=list(m.generation_config.vocoder_lang_code_to_id);log(dict(kind='load',seconds=time.perf_counter()-t,language_codes=codes,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
jobs=[(r,target) for target in ['eng','hin','ben']+[x for x in codes if x not in ('eng','hin','ben')] for r in en]+[(r,target) for r in native for target in ['eng','ben' if r['source_lang']=='hin' else 'hin']]
done={(x.get('id'),x.get('target')) for x in map(json.loads,L.read_text().splitlines()) if x.get('status')=='ok'}
for row,target in jobs:
 if (row['id'],target) in done:continue
 t=time.perf_counter();a,sr=sf.read(I/row['audio'],dtype='float32');assert sr==16000
 try:
  inputs=p(audio=a,sampling_rate=sr,return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**inputs,tgt_lang=target,text_num_beams=1,text_do_sample=False,text_max_new_tokens=96,speech_do_sample=False,return_intermediate_token_ids=True)
  secs=time.perf_counter()-t;txt=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav) and len(wav)<sr*50 and np.isfinite(wav).all() and np.max(np.abs(wav))>1e-6
  name=f'{row["id"]}-to-{target}.wav';sf.write(O/name,wav,sr,subtype='PCM_16');log(dict(**row,target=target,status='ok',translation_text=txt,output_audio=name,output_seconds=len(wav)/sr,inference_seconds=secs,source_speed=len(a)/sr/secs,sha256_output=hashlib.sha256((O/name).read_bytes()).hexdigest(),eos=bool(y.sequences[0,-1].item()==m.generation_config.eos_token_id),peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024));del y,wav
 except Exception as e:log(dict(**row,target=target,status='error',error=repr(e),inference_seconds=time.perf_counter()-t))
 gc.collect()
# Concatenate exact model outputs by conversation (no TTS substitution, no tempo edit).
res=[r for r in map(json.loads,L.read_text().splitlines()) if r.get('status')=='ok'];groups={}
for r in res:groups.setdefault((r['source_lang'],r['target']),[]).append(r)
for (src,target),ls in groups.items():
 ls.sort(key=lambda r:r['id']);expected=2 if src=='eng' else 3
 if len(ls)!=expected:continue
 aa=[]
 for r in ls:aa.extend([sf.read(O/r['output_audio'],dtype='float32')[0],np.zeros(4800,np.float32)])
 wav=np.concatenate(aa[:-1]);filename=f'{src}-to-{target}-dialogue.wav';sf.write(O/filename,wav,16000,subtype='PCM_16');log(dict(kind='combined',source_lang=src,target=target,turns=len(ls),output_audio=filename,output_seconds=len(wav)/16000,inference_seconds=sum(r['inference_seconds'] for r in ls),input_seconds=sum(r['seconds'] for r in ls),sha256_output=hashlib.sha256((O/filename).read_bytes()).hexdigest()))
