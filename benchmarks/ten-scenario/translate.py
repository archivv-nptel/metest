from bench import *
import torch
from transformers import SeamlessM4Tv2Model,SeamlessM4TProcessor
torch=setup_torch();torch.manual_seed(42)
P='/tmp/seamless-bf16';st=time.perf_counter()
p=SeamlessM4TProcessor.from_pretrained(P,local_files_only=True);m=SeamlessM4Tv2Model.from_pretrained(P,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True,low_cpu_mem_usage=True).eval()
emit('translation',stage='load',model='seamless-v2-large-bf16',seconds=time.perf_counter()-st,speech_targets=list(m.generation_config.vocoder_lang_code_to_id))
CODE={'en':'eng','hi':'hin','bn':'ben','es':'spa','fr':'fra','zh':'cmn'}
def infer(kind,ident,source,target,txt,source_audio=None,model=None):
 if any(r.get('kind')==kind and r.get('id')==ident and r.get('model')==model and r.get('target')==target and r.get('status')=='ok' for r in records('translation')):return
 st=time.perf_counter()
 try:
  if source_audio:z=p(audio=pcm(OUT/source_audio),sampling_rate=16000,return_tensors='pt').to(m.device,dtype=m.dtype)
  else:z=p(text=txt,src_lang=source,return_tensors='pt').to(m.device,dtype=m.dtype)
  with torch.inference_mode():y=m.generate(**z,tgt_lang=target,text_num_beams=1,text_do_sample=False,text_max_new_tokens=160,speech_do_sample=False,return_intermediate_token_ids=True)
  sec=time.perf_counter()-st;translation=p.batch_decode(y.sequences,skip_special_tokens=True,clean_up_tokenization_spaces=False)[0];wav=y.waveform[0].detach().float().cpu().numpy().reshape(-1)
  if y.waveform_lengths is not None:wav=wav[:int(y.waveform_lengths.reshape(-1)[0].item())]
  assert len(wav)<16000*90
  emit('translation',kind=kind,id=ident,model=model,source=source,target=target,reference=txt,source_audio=source_audio,translation_text=translation,status='ok',seconds=sec,**save('translation-'+kind+'-'+ident+'-'+str(model or 'direct')+'-'+target,wav,16000),eos=bool(y.sequences[0,-1].item()==m.generation_config.eos_token_id))
 except Exception as ex:emit('translation',kind=kind,id=ident,model=model,source=source,target=target,reference=txt,status='error',error=repr(ex),seconds=time.perf_counter()-st)
 gc.collect()
if sys.argv[1]=='source':
 for r in records('inputs'):
  if r.get('status')=='ok':infer('s2st',r['id'],CODE[r['lang']],r['target'],r['reference'],r['audio'])
else:
 # Translate all actual English replies on English cases, then the translated-input LLM replies back into the source language.
 table={key(c,i):c for c,i,_ in rows}
 for r in records('llm'):
  if r.get('status')=='ok' and r.get('mode')=='actual' and r.get('lang')=='en' and r.get('model')=='lfm':
   infer('reply',r['id'],'eng',table[r['id']]['target'],r['reply'],model=r['model'])
 for r in records('relay-llm'):
  if r.get('status')=='ok' and r.get('model')=='lfm':infer('relay-reply',r['id'],'eng',CODE[r['source_lang']],r['reply'],model=r['model'])
