from pathlib import Path
exec(Path('benchmark_bf16.py').read_text().split('# Stage 1')[0])
from transformers import AutoModelForCTC
from llama_cpp import Llama
from jinja2.sandbox import ImmutableSandboxedEnvironment
lang='bn';tts=TTS(lang);refs=['আমার প্রিয় রং লাল।','দুই আর দুই কত?','আমার প্রিয় রং কী?']
for i,ref in enumerate(refs,4):
 emit({'stage':'input','lang':lang,'turn':i,'ref':ref,**tts.synth(ref,f'bn-{i}-input.wav')})
proc=AutoProcessor.from_pretrained('models/omni-ctc-300m',local_files_only=True);m=AutoModelForCTC.from_pretrained('models/omni-ctc-300m',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
hyps=[]
with torch.inference_mode():
 for i,ref in enumerate(refs,4):
  a=waveform(f'bn-{i}-input.wav');t=time.perf_counter();z=proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=torch.bfloat16);h=proc.batch_decode(m(**z).logits.argmax(-1),skip_special_tokens=True)[0];hyps.append(h);emit({'stage':'asr','model':'OmniASR CTC 300M BF16','lang':'bn','turn':i,'mode':'auto(no hint)','ref':ref,'hyp':h,'cer_pct':score(ref,h),'ms':(time.perf_counter()-t)*1000,'fixture':'additional simple conversation'})
del m
m=Llama(model_path=str(root/'models/qwen-0.8b/Qwen3.5-0.8B-Q4_K_M.gguf'),n_ctx=2048,n_threads=4,n_threads_batch=4,n_gpu_layers=0,verbose=False)
env=ImmutableSandboxedEnvironment(trim_blocks=True,lstrip_blocks=True);env.globals.update(raise_exception=lambda s:None,strftime_now=lambda fmt:'2026-12-25')
template=env.from_string(m.metadata['tokenizer.chat_template']);history=[]
# Bengali native-language instructions, role separation. No facts seeded in prompt; only existing ASR history.
system='তুমি একজন সহায়ক কণ্ঠস্বর সহকারী। ব্যবহারকারী যা বলবে, তার উত্তর স্বাভাবিক বাংলায় এক বাক্যে দাও। ব্যবহারকারীর কথা নিজের কথা হিসেবে বলবে না। আগের কথোপকথনের তথ্য মনে রাখবে। বুঝতে না পারলে ছোট প্রশ্ন করবে।'
for i,(ref,h) in enumerate(zip(refs,hyps),4):
 messages=[{'role':'system','content':system},*history,{'role':'user','content':h}];prompt=template.render(messages=messages,add_generation_prompt=True,enable_thinking=False,tools=None,bos_token='',eos_token='<|im_end|>')
 t=time.perf_counter();first=None;parts=[]
 for x in m.create_completion(prompt,max_tokens=72,temperature=.15,top_p=.9,top_k=40,repeat_penalty=1.10,stop=['<|im_end|>','<|endoftext|>'],stream=True):
  s=x['choices'][0]['text']
  if s:
   if first is None:first=time.perf_counter()-t
   parts.append(s)
 elapsed=time.perf_counter()-t;reply=''.join(parts).strip();history.extend([{'role':'user','content':h},{'role':'assistant','content':reply}])
 spoken=' '.join(''.join(c for c in reply if unicodedata.category(c)!='So' and c not in '*#`<>[]{}').split());row={'stage':'qwen_dialogue','lang':'bn','turn':i,'fixture':'additional simple conversation','ref':ref,'asr':h,'reply':reply,'spoken':spoken,'llm_first_ms':None if first is None else first*1000,'llm_total_ms':elapsed*1000,'llm_tokens':len(m.tokenize(reply.encode(),add_bos=False))}
 try:
  if '<think>' in reply or '</think>' in reply:raise ValueError('Unexpected reasoning tag')
  row.update(tts.synth(spoken,f'bn-{i}-qwen-reply.wav'))
 except Exception as e:row['tts_error']=str(e)
 emit(row)
emit({'stage':'simple_done'})
