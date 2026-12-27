import os,sys,json,time,hashlib,resource,pathlib,traceback,shutil
import numpy as np,soundfile as sf
ROOT=pathlib.Path('/tmp/compact-tts');OUT=pathlib.Path(__file__).resolve().parent;WS=OUT.parent
sys.path[:0]=[str(ROOT/'pkgs'),str(ROOT/'src/tiny-voca-main/src'),str(ROOT/'src/Libra-TTS-main')]
os.environ.update(DIZIONE_DATA=str(ROOT/'models/tiny-voca/phonemizer'),HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',XDG_CACHE_HOME=str(ROOT/'cache'),RAYON_NUM_THREADS='4')
casefile=OUT/'cases.json';cases=json.loads(casefile.read_text());wav=OUT/'wav';wav.mkdir(exist_ok=True)
model=sys.argv[1];out=OUT/(model+'.jsonl')
def log(r):
 r={'model':model,**r};print(json.dumps({k:v for k,v in r.items() if k not in ['reference','parts']},ensure_ascii=False),flush=True)
 with out.open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
def signature(p):return hashlib.sha256(p.read_bytes()).hexdigest()
done={r['id'] for r in map(json.loads,out.read_text().splitlines()) if r.get('status')=='ok'} if out.exists() else set()
t=time.perf_counter();engines={}
try:
 if model=='tiny-voca':
  import torch
  torch.set_num_threads(4);torch.set_num_interop_threads(1)
  from tiny_voca.infer import match_frontend,load_model,speak_text
  cp=ROOT/'models/tiny-voca/tiny-voca.pt';frontend=match_frontend(cp);assert frontend is not None;obj=load_model(cp)
  def synth(text,voice,lang):
   if lang!='en':raise ValueError('Unsupported input language')
   with torch.inference_mode(): a,_=speak_text(obj,text,'M2' if voice=='m' else 'F2',seed=42)
   return a.numpy(),obj.config.sample_rate,'M2' if voice=='m' else 'F2'
  log({'stage':'load','seconds':time.perf_counter()-t,'params':sum(x.numel() for x in obj.parameters()),'frontend':frontend})
 elif model.startswith('sano'):
  import sanotts
  cache=ROOT/'cache/sano'
  conf={'sano-heart':('heart','hfc-nano'),'sano-nano':('heart-nano','hfc-nano'),'sano-26k':('en-hfc-26k','en-hfc-26k'),'sano-native':('heart','hfc-nano')}[model]
  def get(voice,lang):
   name=conf[voice=='m'] if lang=='en' else {'hi':'hi-pratham-nano','bn':'bn-google-nano','zh':'zh-xiaoya-nano'}[lang]
   if name not in engines:
    s=time.perf_counter()
    if lang=='en':engines[name]=sanotts.Synthesizer(name,cache_dir=cache)
    else:
     p=cache/name
     if not p.is_dir() and lang=='zh':
      opts=list(cache.glob('zh-*nano'));assert opts, 'Chinese nano checkpoint unavailable';p=opts[0]
     engines[name]=sanotts.Synthesizer(voice_dir=p)
    log({'stage':'voice-load','voice':name,'seconds':time.perf_counter()-s})
   return engines[name],name
  def synth(text,voice,lang):
   obj,name=get(voice,lang)
   import re
   # The nano engine has a hard phoneme window. Split at sentence boundaries and then bisect only on a length rejection.
   def piece(t):
    try:
     if lang=='zh':
      from sanotts import zh_g2p,frontend
      table=frontend.load_phoneme_table(obj.pack.directory/'piper-phoneme-config.json')
      ids,_=zh_g2p.text_to_phoneme_ids(t,table)
      r=obj.synthesize_ids(ids[ids!=frontend.PAD_ID])
     else:r=obj.synthesize(t)
     return [r.audio],r.sample_rate
    except Exception as e:
     w=t.split()
     if len(w)<=1 or not ('maximum' in str(e) or 'too long' in str(e)):raise
     i=len(w)//2;a,s=piece(' '.join(w[:i]));b,s2=piece(' '.join(w[i:]));assert s==s2;return a+b,s
   chunks=re.split(r'(?<=[.!?।。！？])\s+|(?<=[。！？])',text.strip());audio=[]
   for c in chunks:
    if not c.strip():continue
    a,sr=piece(c);audio.extend(a)
   return np.concatenate([v for i,a in enumerate(audio) for v in ([a,np.zeros(int(.10*sr),np.float32)] if i+1<len(audio) else [a])]),sr,name
  # Warm selected voices once; load measured separately.
  if model!='sano-native':get('f','en');get('m','en')
 elif model=='libra':
  import torch
  torch.set_num_threads(int(os.getenv("LIBRA_THREADS","4")));torch.set_num_interop_threads(1)
  import faulthandler;faulthandler.dump_traceback_later(20,repeat=True)
  from libra_tts import LibraTTS
  # The publisher's native Torch backend explicitly supports eager CPU for tests.
  # No ONNX runtime is imported or executed after the separate telemetry-blocked run.
  obj=LibraTTS(model=str(ROOT/'models/Libra-TTS'),backend='cuda',batch_size=8,compile=False)
  assert obj.backend.device.type=='cpu' and 'onnxruntime' not in sys.modules
  # CPU promotion: preserve every stored FP16 value exactly in FP32, use more precise arithmetic and native CPU matmul.
  # This is an explicit adapted CPU run, not the stock FP16 decoder performance.
  def promote(x):
   if isinstance(x,dict):
    y={k:promote(v) for k,v in x.items()}
    # Publisher uses FP16 convolution kernels [K,I,O], FP32 convolution kernels [O,K,I].
    # Match layout as well as dtype to retain identical mathematical weights.
    w=x.get('w')
    if isinstance(w,torch.Tensor) and w.dtype==torch.float16 and w.ndim==3:
     y['w']=w.permute(2,0,1).contiguous().float()
    return y
   if isinstance(x,list):return [promote(v) for v in x]
   if isinstance(x,torch.Tensor) and x.dtype==torch.float16:return x.float()
   return x
  obj.backend.decoder.params=promote(obj.backend.decoder.params)
  
  log({'stage':'load','seconds':time.perf_counter()-t,'voices':obj.voices,'languages':obj.languages,'device':str(obj.backend.device),'dtype':str(obj.backend.dtype),'batch_size':obj.batch_size,'threads':torch.get_num_threads(),'codec_compute':'FP32 promoted from exact FP16 stored values','backend':'publisher native torch eager'})
  def synth(text,voice,lang):
   v='jon' if voice=='m' else 'nina';a=obj.synthesize(text,voice=v,lang=lang,seed=42);return a,obj.sample_rate,v
 elif model=='phonon40':
  import ptts
  def synth(text,voice,lang):
   if lang not in engines:
    p=WS/'asr-benchmark/phonon40/model' if lang=='en' else WS/'s2s-studio/multilingual/models/phonon-hi'
    if lang not in ('en','hi'):raise ValueError('Unsupported checkpoint language')
    s=time.perf_counter();engines[lang]=ptts.TTS(str(p),device='cpu',lang=lang,quant='q8_0',voice_catalog=str(WS/'asr-benchmark/complex-english/voices'),seed=42,temperature=0.3);log({'stage':'load','lang':lang,'seconds':time.perf_counter()-s})
   v='Easton' if voice=='m' else 'Maeve';p=ROOT/'phonon-scratch.wav';engines[lang].save(str(p),text,voice=v,seed=42);a,sr=sf.read(p,dtype='float32');return a,sr,v
 else:raise ValueError(model)
except Exception as e:log({'stage':'load','status':'error','error':repr(e)});raise
for c in cases:
 ident=c['id'];lang=c['lang']
 if os.getenv('QUICK_ONLY')=='1' and not ident.startswith('quick-'):continue
 if model=='libra' and os.getenv('QUICK_ONLY')!='1':continue
 if ident in done:continue
 if model in ('tiny-voca','sano-heart','sano-nano','sano-26k') and lang!='en':continue
 if model=='sano-native' and lang=='en':continue
 if model=='sano-26k' and ident not in ('01-horror-story','05-numbers-structured','07-dialogue','quick-en'):continue
 if model=='phonon40' and lang not in ('en','hi'):continue
 if model=='phonon40' and lang=='en':
  # Exact previous test data retained, new ASR readback; avoid re-synthesizing identical source.
  m={r['id']:r for r in map(json.loads,(WS/'asr-benchmark/phonon40/manifest.jsonl').read_text().splitlines()) if r.get('status')=='ok'}
  if ident in m:
   r=m[ident];p=wav/f'{model}-{ident}.wav';shutil.copyfile(WS/'asr-benchmark/phonon40'/r['audio'],p);assert signature(p)==r['sha256'];log({'stage':'tts','status':'ok','id':ident,'lang':lang,'reference':r['reference'],'duration':sf.info(p).duration,'elapsed':r['tts_seconds'],'file':p.name,'sha256':signature(p),'previous_baseline':True,'voice':r.get('voice','mixed')});continue
 try:
  print('START',model,ident,flush=True)
  parts=c.get('turns') or [{'text':c['text'],'voice':c['voice']}];waves=[];details=[];start=time.perf_counter()
  if model=='sano-native':get('f',lang);start=time.perf_counter()
  for i,turn in enumerate(parts):
   st=time.perf_counter();a,sr,v=synth(turn['text'],('f' if model in ('sano-heart','sano-nano') and len(parts)==1 else turn['voice']),lang);a=np.asarray(a,np.float32).reshape(-1);assert len(a)>0 and np.isfinite(a).all(), 'empty or nonfinite audio';assert sr==24000
   details.append({'text':turn['text'],'voice':v,'seconds':time.perf_counter()-st,'duration':len(a)/sr});waves.append(a);waves.append(np.zeros(round(.18*sr),np.float32))
  elapsed=time.perf_counter()-start;audio=np.concatenate(waves[:-1]);p=wav/f'{model}-{ident}.wav';sf.write(p,np.clip(audio,-.999,.999),sr,subtype='PCM_16');log({'stage':'tts','status':'ok','lang':lang,'id':ident,'reference':' '.join(x['text'] for x in parts),'parts':details,'duration':len(audio)/sr,'elapsed':elapsed,'file':p.name,'sha256':signature(p),'peak_rss_mib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,'peak':float(np.max(np.abs(audio)))})
 except Exception as e:log({'stage':'tts','lang':lang,'status':'error','id':ident,'error':repr(e)});traceback.print_exc()
