from bench import *
import torch
from transformers import AutoProcessor,AutoModelForCTC,AutoModelForSpeechSeq2Seq
torch=setup_torch();model=sys.argv[1];st=time.perf_counter()
if model=='nano':
 p=AutoProcessor.from_pretrained(A/'nano-model',local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained(A/'nano-model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
 def run(a,lang):
  with torch.inference_mode():
   z=p.apply_transcription_request(a,language=lang,transcript_mode='clean').to(m.device,dtype=m.dtype);y=m.generate(**z,num_beams=1,max_new_tokens=160);return p.decode(y,skip_special_tokens=True,audio_chunk_index=z['audio_chunk_index'])[0]
else:
 p=AutoProcessor.from_pretrained(M/'omni-ctc-300m',local_files_only=True);m=AutoModelForCTC.from_pretrained(M/'omni-ctc-300m',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
 def run(a,lang):
  with torch.inference_mode():
   z=p(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=m.dtype);return p.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0]
emit('reply-asr',stage='load',model=model,seconds=time.perf_counter()-st)
langmap={'eng':'en','hin':'hi','ben':'bn','spa':'es','fra':'fr'}
items=[dict(id=r['id'],lang=langmap[r['target']],audio=r['audio'],ref=r['translation_text'],kind=r['kind']) for r in records('translation') if r.get('status')=='ok']
# Auditory read-back of actual numerical answers, time and recall; all translated outputs plus critical LLM TTS.
items += [dict(id=r['id'],lang=r['lang'],audio=r['audio'],ref=r['spoken'],kind='llm-tts') for r in records('reply-tts') if r.get('status')=='ok' and ('lfm' in r['id'] and any(t in r['id'] for t in ('02-precision','05-noisy','06-memory-t2','07-hindi','08-bengali','10-french')))]
for r in items:
 lang=r['lang']
 if (model=='nano')!=(lang in ('en','es','fr')):continue
 if any(x.get('audio')==r['audio'] and x.get('status')=='ok' for x in records('reply-asr')):continue
 st=time.perf_counter()
 try:
  a=pcm(OUT/r['audio']);hyp=run(a,lang);sec=time.perf_counter()-st
  aa,bb=norm(r['ref'],lang),norm(hyp,lang);e=ed(aa,bb)
  emit('reply-asr',model=model,**r,status='ok',transcript=hyp,metric='WER' if lang in ('en','es','fr') else 'CER',edits=e,reference_units=len(aa),error_rate=e/max(1,len(aa)),audio_seconds=len(a)/16000,seconds=sec)
 except Exception as ex:emit('reply-asr',model=model,**r,status='error',error=repr(ex),seconds=time.perf_counter()-st)
