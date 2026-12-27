import os,sys,time,json,resource,pathlib,threading,unicodedata,re
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',OMP_NUM_THREADS='6',TOKENIZERS_PARALLELISM='false',RAYON_NUM_THREADS='3',HF_HUB_DISABLE_TELEMETRY='1')
from math import gcd
import numpy as np,torch,soundfile as sf
from scipy.signal import resample_poly
from transformers import AutoTokenizer,VitsModel,AutoProcessor
from faster_whisper import WhisperModel
from tokenizers import Tokenizer
sys.path.insert(0,str(pathlib.Path('..').resolve()))
import s2s_studio.llm_engine as le
torch.set_num_threads(5);torch.set_num_interop_threads(1)
root=pathlib.Path('.').resolve();base=root.parent.parent/'asr-benchmark'
out=root/'evidence';out.mkdir(exist_ok=True)
cases={
'hi': ['नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।','समझाइए कि बारिश कैसे होती है।','मेरा नाम और पसंदीदा रंग क्या था?'],
'bn': ['নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।','বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।','আমার নাম আর প্রিয় রং কী ছিল?'],
'es': ['Hola, me llamo Ana y mi color favorito es el azul.','Explícame cómo se forma la lluvia.','¿Cuál era mi nombre y mi color favorito?'],
'fr': ['Bonjour, je m’appelle Camille et ma couleur préférée est le bleu.','Explique-moi comment se forme la pluie.','Quel était mon prénom et ma couleur préférée ?']
}
langs={'hi':'Hindi','bn':'Bengali','es':'Spanish','fr':'French'}
class TTS:
 def __init__(self,lang,force_mms=False):
  self.lang=lang
  if lang=='hi' and not force_mms:
   import ptts
   self.m=ptts.TTS(str(root/'models/phonon-hi'),lang='hi',device='cpu',quant='q8_0',seed=42,temperature=.3);self.sr=self.m.sample_rate;self.name='Phonon 40M Hindi Q8'
  else:
   loc=root/'models'/('mms-'+{'hi':'hin','bn':'ben','es':'spa','fr':'fra'}[lang]);self.tok=AutoTokenizer.from_pretrained(loc,local_files_only=True);self.m=VitsModel.from_pretrained(loc,local_files_only=True).eval();self.sr=self.m.config.sampling_rate;self.name='MMS-TTS '+lang
 def synth(self,text,file):
  t=time.perf_counter();first=None
  if self.name.startswith('Phonon'):
   a=[]
   with self.m.stream(text) as stream:
    for pcm in stream:
     if first is None:first=time.perf_counter()-t
     a.append(np.asarray(pcm,dtype=np.float32).copy())
   audio=np.concatenate(a)
  else:
   with torch.inference_mode():torch.manual_seed(42);audio=self.m(**self.tok(text,return_tensors='pt')).waveform[0].float().numpy()
   first=time.perf_counter()-t
  dur=len(audio)/self.sr
  assert len(audio)>0 and np.isfinite(audio).all() and np.max(np.abs(audio))>1e-6
  sf.write(out/file,audio,self.sr)
  return {'tts':self.name,'first_ms':round(first*1000,2),'total_ms':round((time.perf_counter()-t)*1000,2),'duration_s':dur,'file':file}
def waveform(file):
 a,sr=sf.read(out/file,dtype='float32');g=gcd(sr,16000);return resample_poly(a,16000//g,sr//g)
def clean(s):
 return ''.join(c.lower() for c in unicodedata.normalize('NFC',s) if unicodedata.category(c)[0] not in ('P','S','Z','C'))
def edit(a,b):
 r=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  r2=[i]
  for j,y in enumerate(b,1):r2.append(min(r2[-1]+1,r[j]+1,r[j-1]+(x!=y)))
  r=r2
 return r[-1]
def score(ref,hyp):
 a,b=clean(ref),clean(hyp);return round(100*edit(a,b)/max(1,len(a)),2)
def emit(row):
 with (out/'results.jsonl').open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
 print(json.dumps(row,ensure_ascii=False),flush=True)
# Stage 1 recovered inputs from prior measured run, generate only missing files.
records=[json.loads(x) for x in (out/'results.jsonl').read_text().splitlines()]
for lang,lines in cases.items():
 pending=[(i,ref) for i,ref in enumerate(lines,1) if not (out/f'{lang}-{i}-input.wav').exists()]
 if pending:
  tts=TTS(lang)
  for i,ref in pending:emit({'stage':'input','lang':lang,'turn':i,'ref':ref,**tts.synth(ref,f'{lang}-{i}-input.wav')})
  del tts
# Stage 2: use the original BF16 Cohere model on CPU rather than ONNX.
from transformers import AutoModelForSpeechSeq2Seq
p=AutoProcessor.from_pretrained(base/'nano-model',local_files_only=True)
t=time.perf_counter();q=AutoModelForSpeechSeq2Seq.from_pretrained(base/'nano-model',dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval();emit({'stage':'load','model':'Cohere Nano BF16','ms':(time.perf_counter()-t)*1000})
with torch.inference_mode():
 for lang,lines in cases.items():
  for i,ref in enumerate(lines,1):
   a=waveform(f'{lang}-{i}-input.wav')
   if lang in ('hi','bn') and i==1:
    try:p.apply_transcription_request(a,language=lang,transcript_mode='clean');emit({'stage':'cohere_forced','lang':lang,'status':'unexpected accepted'})
    except Exception as e:emit({'stage':'cohere_forced','lang':lang,'status':'rejected','error':str(e)})
   t=time.perf_counter()
   try:
    x=p.apply_transcription_request(a,language=lang if lang in ('es','fr') else None,transcript_mode='clean').to(q.device,dtype=q.dtype);y=q.generate(**x,num_beams=1,max_new_tokens=96);h=p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0];emit({'stage':'asr','model':'Cohere Nano BF16','lang':lang,'turn':i,'mode':'forced' if lang in ('es','fr') else 'auto','ref':ref,'hyp':h,'cer_pct':score(ref,h),'ms':(time.perf_counter()-t)*1000})
   except Exception as e:emit({'stage':'asr','model':'Cohere Nano BF16','lang':lang,'turn':i,'error':str(e),'ms':(time.perf_counter()-t)*1000})
del q
t=time.perf_counter();w=WhisperModel(str(root/'models/whisper-small'),device='cpu',compute_type='int8',cpu_threads=6,num_workers=1,local_files_only=True);emit({'stage':'load','model':'Whisper small INT8','ms':(time.perf_counter()-t)*1000})
hyps={}
for lang,lines in cases.items():
 for i,ref in enumerate(lines,1):
  a=waveform(f'{lang}-{i}-input.wav')
  for mode in ['auto','forced']:
   t=time.perf_counter();segments,info=w.transcribe(a,language=lang if mode=='forced' else None,beam_size=1,temperature=0,condition_on_previous_text=False,max_new_tokens=96);h=' '.join(s.text.strip() for s in segments).strip();row={'stage':'asr','model':'Whisper small INT8','lang':lang,'turn':i,'mode':mode,'ref':ref,'hyp':h,'detected':info.language,'language_probability':info.language_probability,'cer_pct':score(ref,h),'ms':(time.perf_counter()-t)*1000};emit(row)
   if mode=='forced':hyps[lang,i]=h
del w
# Stage 3: hot existing LLM; actual ASR text (no correction) -> response -> matching speech.
t=time.perf_counter();llm=le.LLM(root.parent/'models/llm/LFM3-1.7B-Q4_K_M.gguf',threads=4);llm.fast=True;emit({'stage':'load','model':'LFM3 1.7B Q4_K_M','ms':(time.perf_counter()-t)*1000})
for lang,lines in cases.items():
 history=[];tts=TTS(lang)
 le.PROMPT=f'You are a friendly voice assistant. Respond only in {langs[lang]} using its native script, in one or two short natural sentences. Remember the user’s name and favorite color. Do not use Markdown, emoji, thinking tags or English unless necessary.'
 for i,ref in enumerate(lines,1):
  hyp=hyps[lang,i];start=time.perf_counter();first=None;parts=[]
  for part in llm.generate(history,hyp,threading.Event(),max_tokens=80):
   if first is None:first=time.perf_counter()-start
   parts.append(part)
  elapsed=time.perf_counter()-start;response=''.join(parts).strip()
  history.extend([{'role':'user','content':hyp},{'role':'assistant','content':response}])
  row={'stage':'dialogue','lang':lang,'turn':i,'ref':ref,'asr':hyp,'reply':response,'llm_first_ms':None if first is None else first*1000,'llm_total_ms':elapsed*1000,'llm_tokens':llm.last_generated_tokens,'peak_mem_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024}
  # Do not translate or silently replace the model's text. Strip only markup/emoji for synthesis.
  spoken=' '.join(''.join(c for c in response if unicodedata.category(c)!='So' and c not in '*#`<>[]{}').split());row['spoken']=spoken
  try:
   if not spoken:raise ValueError('empty reply')
   row.update(tts.synth(spoken,f'{lang}-{i}-reply.wav'))
  except Exception as e:row['tts_error']=str(e)
  emit(row)
 del tts
emit({'stage':'done','peak_mem_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
