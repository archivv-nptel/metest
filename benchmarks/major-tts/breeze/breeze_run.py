import pathlib,os,ctypes as C,time,json,hashlib,re,resource,sys
import numpy as np,soundfile as sf
D=pathlib.Path(__file__).resolve().parent;W=D.parent;O=D/'breeze';O.mkdir(exist_ok=True);p=pathlib.Path(sys.argv[1]);assert p.is_file();os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',BREEZE_TE_THREADS='6',RAYON_NUM_THREADS='6')
lib=C.CDLL(str(next((W/'breeze-benchmark/runtime').glob('*/libbreeze.so'))))
class Request(C.Structure):_fields_=[('text',C.c_char_p),('instruction',C.c_char_p),('ref_text',C.c_char_p),('ref_audio',C.POINTER(C.c_float)),('ref_audio_len',C.c_int),('cfg_scale',C.c_float),('seed',C.c_int),('max_new_tokens',C.c_int),('split_chars',C.c_int),('temperature',C.c_float),('top_k',C.c_int),('top_p',C.c_float),('repetition_penalty',C.c_float)]
CB=C.CFUNCTYPE(C.c_int,C.POINTER(C.c_float),C.c_int,C.c_void_p)
lib.breeze_init.argtypes=[C.c_char_p,C.c_int];lib.breeze_init.restype=C.c_void_p;lib.breeze_free.argtypes=[C.c_void_p];lib.breeze_sample_rate.argtypes=[C.c_void_p];lib.breeze_sample_rate.restype=C.c_int;lib.breeze_generate.argtypes=[C.c_void_p,C.POINTER(Request),CB,C.c_void_p];lib.breeze_generate.restype=C.c_int;lib.breeze_last_error.restype=C.c_char_p
h=lib.breeze_init(str(p).encode(),0);assert h,lib.breeze_last_error();sr=lib.breeze_sample_rate(h);assert sr==24000
cases={x['id']:x for x in json.loads((D/'cases.json').read_text())};req=json.loads((D/'breeze-requests.json').read_text())['requests']
for arg in sys.argv[2:]:
 if arg.startswith('--ids='):
  ids=set(arg.split('=',1)[1].split(','));req=[r for r in req if r['id'] in ids]
 if arg=='--long-first':req.sort(key=lambda r:0 if r['id']=='10-long-horror-explainer' else 1)
def log(x):
 print(json.dumps(x,ensure_ascii=False),flush=True)
 with (O/'metrics.jsonl').open('a') as f:f.write(json.dumps(x,ensure_ascii=False)+'\n')
def split(text,maxchars=130):
 # Preserve original text, avoid cutting decimals: split at whitespace between words or Chinese punctuation.
 if len(text)<=maxchars:return [text]
 parts=re.split(r'(?<=[.!?。！？])\s+|(?<=[。！？])',text.strip());r=[]
 for a in parts:
  if len(a)<=maxchars:r.append(a);continue
  if ' ' not in a:r.extend(a[i:i+maxchars] for i in range(0,len(a),maxchars));continue
  b=''
  for w in a.split():
   if b and len(b)+1+len(w)>maxchars:r.append(b);b=''
   b=(b+' '+w).strip()
  if b:r.append(b)
 return [x for x in r if x.strip()]
try:
 for x in req:
  ident=x['id'];c=cases[ident];out=O/(ident+'.wav')
  if out.exists():continue
  text=x['text'];parts=split(text);part_dir=O/(ident+'-parts');part_dir.mkdir(exist_ok=True);logs=[];joined=[];total=0
  for i,part in enumerate(parts):
   fp=part_dir/f'{i:03}.wav';mp=part_dir/f'{i:03}.json'
   if fp.exists() and mp.exists():
    a,s=sf.read(fp,dtype='float32');assert s==sr;meta=json.loads(mp.read_text());total+=meta['tts_s'];joined.append(a);continue
   q=Request();q.text=part.encode();q.instruction=('Speak Mandarin Chinese naturally and clearly.' if c['lang']=='zh' else ('Speak clearly in a warm female voice.' if c['gender']=='f' else 'Speak clearly in a calm male voice.')).encode();q.cfg_scale=1.;q.seed=42;q.max_new_tokens=max(150,min(480,2*len(part)+110));q.split_chars=600
   blocks=[];start=time.perf_counter();first=None
   stamp=[None]
   def cb(p,n,_):
    if n>0:
     if stamp[0] is None:stamp[0]=time.perf_counter()
     blocks.append(np.ctypeslib.as_array(p,shape=(n,)).copy())
    return 0
   print('START',ident,i,len(parts),flush=True);rc=lib.breeze_generate(h,C.byref(q),CB(cb),None);elapsed=time.perf_counter()-start;a=np.concatenate(blocks) if blocks else np.zeros(0,np.float32);assert len(a)>0 and np.isfinite(a).all() and rc==0,(ident,i,rc,lib.breeze_last_error());sf.write(fp,a,sr,subtype='PCM_16');meta={'id':ident,'part':i,'text':part,'tts_s':elapsed,'duration':len(a)/sr,'first_audio_s':stamp[0]-start if stamp[0] else None,'possible_cap_reached':len(a)>=q.max_new_tokens*1920-1920};mp.write_text(json.dumps(meta,ensure_ascii=False));log(meta);total+=elapsed;joined.append(a)
  a=np.concatenate([x for i,a in enumerate(joined) for x in ([a,np.zeros(2400,np.float32)] if i+1<len(joined) else [a])]);sf.write(out,a,sr,subtype='PCM_16');log({'model':'breeze','id':ident,'tts_s':total,'duration':len(a)/sr,'file':str(out.relative_to(D)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'parts':len(parts),'peak_rss_mb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024})
finally:lib.breeze_free(h)
