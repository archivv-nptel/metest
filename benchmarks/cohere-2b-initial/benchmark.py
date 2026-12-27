import os,sys,math,time,json,resource,pathlib,unicodedata,re,traceback
os.environ['HF_HUB_OFFLINE']='1';os.environ['TRANSFORMERS_OFFLINE']='1';os.environ['TOKENIZERS_PARALLELISM']='false'
import numpy as np,torch,transformers,soundfile as sf
from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
P=pathlib.Path('results.jsonl');done={r['name'] for r in (json.loads(line) for line in P.read_text().splitlines()) if r.get('type')=='test'} if P.exists() else set();torch.set_num_threads(min(8,os.cpu_count() or 8));torch.set_num_interop_threads(1)
def log(row):
 with P.open('a') as f:f.write(json.dumps(row,ensure_ascii=False,default=str)+'\n')
 print(json.dumps(row,ensure_ascii=False,default=str)[:700],flush=True)
def norm(s):
 s=unicodedata.normalize('NFKC',s).casefold();return ' '.join(''.join(' ' if unicodedata.category(c)[0] in 'PS' else c for c in s).split())
def edit(a,b):
 q=list(range(len(b)+1))
 for i,e in enumerate(a,1):
  p=[i]
  for j,k in enumerate(b,1):p.append(min(p[-1]+1,q[j]+1,q[j-1]+(e!=k)))
  q=p
 return q[-1]
def score(ref,hyp,lang):
 u,v=norm(ref),norm(hyp);char=lang in ('zh','ja','ko');a=list(u.replace(' ','')) if char else u.split();b=list(v.replace(' ','')) if char else v.split();err=edit(a,b);return {'metric':'CER' if char else 'WER','errors':err,'units':len(a),'rate':err/len(a) if a else None,'normalized_exact':a==b}
def dur(p):return sf.info(p).duration
def peak():return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
start=time.perf_counter();p=AutoProcessor.from_pretrained('model',local_files_only=True);m=AutoModelForSpeechSeq2Seq.from_pretrained('model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();log({'type':'load','seconds':time.perf_counter()-start,'dtype':str(m.dtype),'torch':torch.__version__,'transformers':transformers.__version__,'device':str(m.device),'parameters':sum(t.numel() for t in m.parameters()),'threads':torch.get_num_threads(),'peak_rss_mib':peak()})
@torch.inference_mode()
def run(name,path,ref,language='en',mode='verbatim',score_lang=None,align=None,forced=False,beams=1,expected_error=False,**kw):
 if name in done: return
 t=time.perf_counter();row={'type':'test','name':name,'language':language,'mode':mode,'beams':beams}
 try:
  ds=[dur(x) for x in path] if isinstance(path,list) and all(isinstance(x,str) for x in path) else [dur(path)] if isinstance(path,str) else [len(path)/16000] if isinstance(path,np.ndarray) else [0]
  x=p.apply_transcription_request(path,language=language,transcript_mode=mode).to(m.device,dtype=m.dtype);t1=time.perf_counter();row['chunks']=x['audio_chunk_index'];
  if forced:
   enc=m.model.encoder(x['input_features'],attention_mask=x['attention_mask'],output_hidden_states=True);z=m.get_alignment_logits(enc,x['input_features'],x['attention_mask']);ts=p.align_word_timestamps(ref,z,x['attention_mask'],language=language,audio_chunk_index=x['audio_chunk_index']);row['alignment']=ts;row['transcript']=ref
  else:
   o=m.generate(**x,num_beams=beams, max_new_tokens=512,**({'return_alignment_logits':True} if align=='10ms' else {'return_word_timestamp_logits':True} if align=='80ms' else {}));seq=o.sequences if hasattr(o,'sequences') else o;tr=p.decode(seq,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index']);row['transcript']=tr;refs=ref if isinstance(ref,list) else [ref];langs=score_lang if isinstance(score_lang,list) else [score_lang or language or 'en']*len(refs);row['scores']=[score(r,h,l) for r,h,l in zip(refs,tr,langs)];row['reference']=ref;row['output_tokens']=int(seq.shape[-1]);
   if align:
    ts=p.align_word_timestamps(p.decode(seq,skip_special_tokens=True),o.alignment_logits,x['attention_mask'],language=language,audio_chunk_index=x['audio_chunk_index']);row['alignment']=ts
  row.update({'audio_s':sum(ds),'preprocess_s':t1-t,'total_s':time.perf_counter()-t,'peak_rss_mib':peak(),'status':'unexpected_success' if expected_error else 'ok'}); row['rtfx']=row['audio_s']/row['total_s']
 except Exception as e:row.update({'status':'expected_rejection' if expected_error else 'error','error':type(e).__name__+': '+str(e),'total_s':time.perf_counter()-t,'peak_rss_mib':peak()})
 log(row); return row
s=json.load(open('samples/manifest.json')); by={r['name']:r for r in s}; clean=by['clean'];run('clean_with_timestamps',clean['path'],clean['reference'],align='10ms');run('clean_auto',clean['path'],clean['reference'],language=None);run('clean_80ms',clean['path'],clean['reference'],align='80ms');run('forced_alignment',clean['path'],clean['reference'],forced=True);run('repeat_clean',clean['path'],clean['reference']);run('beam3',clean['path'],clean['reference'],beams=3)
for r in s:
 if r['name']=='clean':continue
 run(r['name'],r['path'],r['reference'])
 if r['name']=='disfluencies':run('disfluencies_clean',r['path'],'I think we should start the meeting now.',mode='clean')
fixture=json.load(open('fixtures.json'))['samples'];seen=set()
for f in fixture:
 lang=f['language']; path=str(pathlib.Path('model/tests')/f['audio']); run('official_'+f['sample_id'],path,f['reference'],language=lang,score_lang=lang)
 if lang not in seen:run('auto_'+f['sample_id'],path,f['reference'],language=None,score_lang=lang);seen.add(lang)
f=next(f for f in fixture if f['language']=='es');run('mixed_batch',[clean['path'],str(pathlib.Path('model/tests')/f['audio'])],[clean['reference'],f['reference']],language=[None,'es'],score_lang=['en','es'])
run('invalid_language',clean['path'],clean['reference'],language='zz',expected_error=True);run('invalid_mode',clean['path'],clean['reference'],mode='invalid',expected_error=True);run('empty_array',np.array([],dtype=np.float32),'',expected_error=True)
# Alternating real English/Spanish speech in one file; artificial, not conversational code-switching.
import subprocess
es=next(f for f in fixture if f['language']=='es'); ep=str(pathlib.Path('model/tests')/es['audio']);subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',clean['path'],'-i',ep,'-filter_complex','[0:a][1:a]concat=n=2:v=0:a=1','samples/mixed_en_es.wav'],check=True);run('mixed_language_single','samples/mixed_en_es.wav',clean['reference']+' '+es['reference'],language=None,score_lang='en')
log({'type':'completed','peak_rss_mib':peak()})
