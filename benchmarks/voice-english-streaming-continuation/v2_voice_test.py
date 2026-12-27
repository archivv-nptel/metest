import os,pathlib,json,time,resource,hashlib,gc
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false')
import torch,numpy as np,soundfile as sf
from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
D=pathlib.Path(__file__).parent;I=D/'input';O=D/'results'/'v2-voices';O.mkdir(exist_ok=True,parents=True);M=D/'models'/'seamless-bf16';L=O/'results.jsonl'
def log(r):
 with L.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(r,ensure_ascii=False),flush=True)
torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42);t=time.perf_counter();p=SeamlessM4TProcessor.from_pretrained(M,local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained(M,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval();log(dict(kind='load',seconds=time.perf_counter()-t,spkr_count=m.config.vocoder_num_spkrs,lang_id=m.generation_config.vocoder_lang_code_to_id['ben']))
rows=json.loads((I/'manifest.json').read_text())[:2];P=D/'previous'/'evidence';prev=json.loads((P/'source.json').read_text());jobs=[(r,'ben',speaker,I/r['audio']) for speaker in [0,1,10,16,38,45,63,72] for r in rows]+[(dict(id='long-en-'+str(r['chunk']),source_lang='eng',reference=r['reference'],audio=r['audio'],seconds=r['source_seconds']), 'eng',0,P/r['audio']) for r in prev['chunks']]
done={(x.get('id'),x.get('target'),x.get('speaker_id')) for x in map(json.loads,L.read_text().splitlines()) if x.get('status')=='ok'}
for row,target,spk,path in jobs:
 if (row['id'],target,spk) in done:continue
 t=time.perf_counter();a,sr=sf.read(path,dtype='float32');assert sr==16000
 try:
  inputs=p(audio=a,sampling_rate=sr,return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**inputs,tgt_lang=target,speaker_id=spk,text_num_beams=1,text_do_sample=False,text_max_new_tokens=180,speech_do_sample=False,return_intermediate_token_ids=True)
  sec=time.perf_counter()-t;txt=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav) and np.isfinite(wav).all() and np.max(np.abs(wav))>1e-6
  name=f'{row["id"]}-to-{target}-speaker-{spk}.wav';sf.write(O/name,wav,sr,subtype='PCM_16');unit_sha=hashlib.sha256(y.unit_sequences.detach().cpu().numpy().tobytes()).hexdigest();log(dict(**row,target=target,speaker_id=spk,status='ok',translation_text=txt,unit_sha256=unit_sha,output_audio=name,output_seconds=len(wav)/sr,inference_seconds=sec,sha256_output=hashlib.sha256((O/name).read_bytes()).hexdigest(),peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024));del y,wav
 except Exception as e:log(dict(**row,target=target,speaker_id=spk,status='error',error=repr(e),inference_seconds=time.perf_counter()-t))
 gc.collect()
