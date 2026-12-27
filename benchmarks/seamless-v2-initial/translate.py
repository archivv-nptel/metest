import os,pathlib,json,time,sys,resource,hashlib,gc
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',HF_HUB_DISABLE_TELEMETRY='1')
import numpy as np,soundfile as sf,torch
from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';M=pathlib.Path('/tmp/seamless-bf16')
LOG=E/'translation.jsonl'
def log(r):
 with LOG.open('a',encoding='utf8') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
 print(json.dumps(r,ensure_ascii=False),flush=True)
def mem():return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
torch.set_num_threads(6);torch.set_num_interop_threads(1);torch.manual_seed(42)
t=time.perf_counter()
p=SeamlessM4TProcessor.from_pretrained(str(M),local_files_only=True)
print('PROCESSOR_READY',time.perf_counter()-t,flush=True)
m=SeamlessM4Tv2Model.from_pretrained(str(M),dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval()
sr=int(m.config.sampling_rate);assert sr==16000
log(dict(type='load',seconds=time.perf_counter()-t,threads=torch.get_num_threads(),sample_rate=sr,dtype=str(m.dtype),process_peak_mib=mem(),text_target_codes=list(m.generation_config.text_decoder_lang_to_code_id),speech_target_codes=list(m.generation_config.vocoder_lang_code_to_id)))
source=json.loads((E/'source.json').read_text())
done={(x.get('kind'),x.get('lang'),x.get('chunk')) for x in map(json.loads,LOG.read_text().splitlines()) if x.get('status')=='ok'} if LOG.exists() else set()
def pack_audio(audio,sr):
 assert sr==16000 and audio.ndim==1 and len(audio)>0 and np.isfinite(audio).all()
 return p(audio=audio,sampling_rate=sr,return_tensors='pt').to(m.device,dtype=m.dtype)
def infer(kind,lang,chunk,inputs,reference,source_audio=None):
 if (kind,lang,chunk) in done:return
 print('START',kind,lang,chunk,flush=True);t=time.perf_counter()
 try:
  kwargs=dict(tgt_lang=lang,text_num_beams=1,text_do_sample=False,text_max_new_tokens=180,speech_do_sample=False,return_intermediate_token_ids=True)
  with torch.inference_mode():y=m.generate(**inputs,**kwargs)
  elapsed=time.perf_counter()-t
  text=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0]
  wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav)>0 and np.isfinite(wav).all() and len(wav)<sr*90, (len(wav),len(wav)/sr)
  fname=f'{kind}-{lang}-{chunk}.wav';sf.write(E/fname,wav,sr,subtype='PCM_16')
  log(dict(kind=kind,lang=lang,chunk=chunk,status='ok',source_reference=reference,source_audio=source_audio,translation_text=text,audio=fname,sample_rate=sr,audio_seconds=len(wav)/sr,inference_seconds=elapsed,rtfx=(len(wav)/sr)/elapsed,peak_rss_mib=mem(),text_tokens=int(y.sequences.shape[-1]),eos=bool(y.sequences[0,-1].item()==m.generation_config.eos_token_id),units=int(y.unit_sequences.shape[-1]),peak_sample=float(np.abs(wav).max()),clipping_percent=float((np.abs(wav)>=.999).mean()*100),sha256=hashlib.sha256((E/fname).read_bytes()).hexdigest()))
  del y,wav
 except Exception as e:
  log(dict(kind=kind,lang=lang,chunk=chunk,status='error',error=repr(e),elapsed=time.perf_counter()-t,peak_rss_mib=mem()));raise
 gc.collect()
def combine(lang):
 rows=[r for r in map(json.loads,LOG.read_text().splitlines()) if r.get('kind')=='s2st' and r.get('lang')==lang and r.get('status')=='ok']
 by={int(x['chunk']):x for x in rows}
 if len(by)!=len(source['chunks']):return
 parts=[]
 for i in range(1,len(by)+1):
  a,sr=sf.read(E/by[i]['audio'],dtype='float32');assert sr==16000
  parts.append(a)
  if i<len(by):parts.append(np.zeros(3200,np.float32))
 a=np.concatenate(parts);sf.write(E/f'english-to-{lang}-complete.wav',a,16000,subtype='PCM_16');log(dict(type='combined',lang=lang,source_seconds=120,audio_seconds=len(a)/16000,tts_inference_seconds=sum(x['inference_seconds'] for x in by.values()),filename=f'english-to-{lang}-complete.wav',chunks=len(by),sha256=hashlib.sha256((E/f'english-to-{lang}-complete.wav').read_bytes()).hexdigest()))
def do_s2st(lang):
 for r in source['chunks']:
  audio,sr=sf.read(E/r['audio'],dtype='float32')
  infer('s2st',lang,r['chunk'],pack_audio(audio,sr),r['reference'],r['audio'])
 combine(lang)
def do_reply(lang):
 for r in json.loads((E/'llm-replies.json').read_text()):
  txt=r['spoken_normalized'];assert txt
  inputs=p(text=txt,src_lang='eng',return_tensors='pt').to(m.device,dtype=m.dtype)
  infer('llm-reply',lang,r['model'],inputs,txt)
if __name__=='__main__':
 langs=sys.argv[1:] or ['hin','ben']
 for lang in langs:
  do_s2st(lang)
  do_reply(lang)
