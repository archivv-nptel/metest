from pathlib import Path
exec(Path('benchmark_bf16.py').read_text().split('# Stage 1')[0])
from llama_cpp import Llama
from jinja2.sandbox import ImmutableSandboxedEnvironment
results=[json.loads(line) for line in (out/'results.jsonl').read_text().splitlines()]
hyp={(r['lang'],r['turn']):r['hyp'] for r in results if r.get('stage')=='asr' and r.get('model')=='OmniASR CTC 300M BF16'}
t=time.perf_counter()
m=Llama(model_path=str(root/'models/qwen-0.8b/Qwen3.5-0.8B-Q4_K_M.gguf'),n_ctx=2048,n_threads=4,n_threads_batch=4,n_gpu_layers=0,verbose=False)
tmpl=m.metadata.get('tokenizer.chat_template')
if not tmpl:raise ValueError('Missing embedded official chat template')
env=ImmutableSandboxedEnvironment(trim_blocks=True,lstrip_blocks=True)
def raise_exception(message):raise ValueError(message)
env.globals.update(raise_exception=raise_exception,strftime_now=lambda fmt:'2026-12-25')
template=env.from_string(tmpl)
emit({'stage':'load','model':'Qwen3.5 0.8B Q4_K_M','ms':(time.perf_counter()-t)*1000})
for lang in ('hi','bn'):
 history=[];tts=TTS(lang);prompt_text=f'You are a friendly voice assistant. Reply only in {langs[lang]} using its native script. In one or two short natural sentences, answer the question. Remember the user’s name and favorite color. No Markdown, emoji, thinking or English.'
 for i,ref in enumerate(cases[lang],1):
  h=hyp[lang,i];messages=[{'role':'system','content':prompt_text},*history,{'role':'user','content':h}];prompt=template.render(messages=messages,add_generation_prompt=True,enable_thinking=False,tools=None,bos_token='',eos_token='<|im_end|>')
  start=time.perf_counter();first=None;parts=[]
  for x in m.create_completion(prompt,max_tokens=96,temperature=.2,top_p=.9,top_k=40,repeat_penalty=1.10,stop=['<|im_end|>','<|endoftext|>'],stream=True):
   s=x['choices'][0]['text']
   if s:
    if first is None:first=time.perf_counter()-start
    parts.append(s)
  elapsed=time.perf_counter()-start;reply=''.join(parts).strip()
  history.extend([{'role':'user','content':h},{'role':'assistant','content':reply}]);spoken=' '.join(''.join(c for c in reply if unicodedata.category(c)!='So' and c not in '*#`<>[]{}').split())
  row={'stage':'qwen_dialogue','lang':lang,'turn':i,'ref':ref,'asr':h,'reply':reply,'spoken':spoken,'llm_first_ms':None if first is None else first*1000,'llm_total_ms':elapsed*1000,'llm_tokens':len(m.tokenize(reply.encode(),add_bos=False))}
  try:
   if '<think>' in reply or '</think>' in reply:raise ValueError('Unexpected reasoning tag; not synthesized')
   row.update(tts.synth(spoken,f'{lang}-{i}-qwen-reply.wav'))
  except Exception as e:row['tts_error']=str(e)
  emit(row)
 del tts
emit({'stage':'qwen_done','peak_mem_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
