from pathlib import Path
exec(Path('benchmark_bf16.py').read_text().split('# Stage 1')[0])
from transformers import AutoModelForCTC
t=time.perf_counter();proc=AutoProcessor.from_pretrained('models/omni-ctc-300m',local_files_only=True);model=AutoModelForCTC.from_pretrained('models/omni-ctc-300m',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();emit({'stage':'load','model':'OmniASR CTC 300M BF16','ms':(time.perf_counter()-t)*1000,'parameters':sum(x.numel() for x in model.parameters())})
hyp={}
with torch.inference_mode():
 for lang,lines in cases.items():
  for i,ref in enumerate(lines,1):
   a=waveform(f'{lang}-{i}-input.wav');t=time.perf_counter();x=proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);logits=model(**x).logits;h=proc.batch_decode(logits.argmax(-1),skip_special_tokens=True)[0];hyp[lang,i]=h;emit({'stage':'asr','model':'OmniASR CTC 300M BF16','lang':lang,'turn':i,'mode':'auto(no hint)','ref':ref,'hyp':h,'cer_pct':score(ref,h),'ms':(time.perf_counter()-t)*1000})
 for lang in ('hi','bn'):
  for x in json.loads((root/'real'/({'hi':'hi_in','bn':'bn_in'}[lang]+'.json')).read_text()):
   a,sr=sf.read(root/'real'/x['file'],dtype='float32');g=gcd(sr,16000);a=resample_poly(a,16000//g,sr//g);t=time.perf_counter();z=proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=proc.batch_decode(model(**z).logits.argmax(-1),skip_special_tokens=True)[0];emit({'stage':'independent_asr','model':'OmniASR CTC 300M BF16','lang':lang,'source':x['source'],'file':'real/'+x['file'],'duration_s':len(a)/16000,'ref':x['text'],'hyp':h,'cer_pct':score(x['text'],h),'ms':(time.perf_counter()-t)*1000})
 for i,ref in enumerate(cases['hi'],1):
  a=waveform(f'hi-{i}-mms-input.wav');t=time.perf_counter();z=proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=proc.batch_decode(model(**z).logits.argmax(-1),skip_special_tokens=True)[0];emit({'stage':'independent_asr','model':'OmniASR CTC 300M BF16','lang':'hi','source':'MMS Hindi generated comparison','file':f'evidence/hi-{i}-mms-input.wav','duration_s':len(a)/16000,'ref':ref,'hyp':h,'cer_pct':score(ref,h),'ms':(time.perf_counter()-t)*1000})
del model
# Test corrected ASR stack on Hindi and Bengali, passing unmodified ASR output to LFM3.
t=time.perf_counter();llm=le.LLM(root.parent/'models/llm/LFM3-1.7B-Q4_K_M.gguf',threads=4);llm.fast=True
for lang in ('hi','bn'):
 history=[];tts=TTS(lang)
 le.PROMPT=f'You are a friendly voice assistant. Respond only in {langs[lang]} using its native script, in one or two short natural sentences. Remember the user’s name and favorite color. Do not use Markdown, emoji, thinking tags or English unless necessary.'
 for i,ref in enumerate(cases[lang],1):
  h=hyp[lang,i];start=time.perf_counter();first=None;parts=[]
  for part in llm.generate(history,h,threading.Event(),max_tokens=80):
   if first is None:first=time.perf_counter()-start
   parts.append(part)
  elapsed=time.perf_counter()-start;reply=''.join(parts).strip();history.extend([{'role':'user','content':h},{'role':'assistant','content':reply}]);spoken=' '.join(''.join(c for c in reply if unicodedata.category(c)!='So' and c not in '*#`<>[]{}').split())
  row={'stage':'omni_dialogue','lang':lang,'turn':i,'ref':ref,'asr':h,'reply':reply,'spoken':spoken,'llm_first_ms':None if first is None else first*1000,'llm_total_ms':elapsed*1000,'llm_tokens':llm.last_generated_tokens}
  try:row.update(tts.synth(spoken,f'{lang}-{i}-omni-reply.wav'))
  except Exception as e:row['tts_error']=str(e)
  emit(row)
 del tts
emit({'stage':'omni_done','peak_mem_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
