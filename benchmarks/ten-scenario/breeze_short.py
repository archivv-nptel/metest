from bench import *
import ctypes as C
sys.path.insert(0,str(ROOT/'breeze-benchmark'))
from bench import rows # current benchmark
class Request(C.Structure):
 _fields_=[('text',C.c_char_p),('instruction',C.c_char_p),('ref_text',C.c_char_p),('ref_audio',C.POINTER(C.c_float)),('ref_audio_len',C.c_int),('cfg_scale',C.c_float),('seed',C.c_int),('max_new_tokens',C.c_int),('split_chars',C.c_int),('temperature',C.c_float),('top_k',C.c_int),('top_p',C.c_float),('repetition_penalty',C.c_float)]
CB=C.CFUNCTYPE(C.c_int,C.POINTER(C.c_float),C.c_int,C.c_void_p)
os.environ['BREEZE_TE_THREADS']='4'
lib=C.CDLL(str(next((ROOT/'breeze-benchmark/runtime').glob('*/libbreeze.so'))))
lib.breeze_init.argtypes=[C.c_char_p,C.c_int];lib.breeze_init.restype=C.c_void_p
lib.breeze_free.argtypes=[C.c_void_p];lib.breeze_sample_rate.argtypes=[C.c_void_p];lib.breeze_sample_rate.restype=C.c_int
lib.breeze_generate.argtypes=[C.c_void_p,C.POINTER(Request),CB,C.c_void_p];lib.breeze_generate.restype=C.c_int;lib.breeze_last_error.restype=C.c_char_p
t=time.perf_counter();h=lib.breeze_init(b'/tmp/breeze-ten/model.gguf',0)
if not h:raise RuntimeError(lib.breeze_last_error())
sr=lib.breeze_sample_rate(h);emit('tts',stage='load',model='breeze-q4_k',seconds=time.perf_counter()-t)
try:
 chosen=[('02-precision-short','en','Zero point zero zero three.'),('03-horror-short','en','Someone is inside the locked room.')]
 chosen.append(('11-mandarin-probe-t1','zh','你好，今天我们学习科学。'))
 for ident,lang,txt in chosen:
  if any(r.get('model')=='breeze-q4_k' and r.get('id')==ident and r.get('status')=='ok' for r in records('tts')):continue
  req=Request();req.text=txt.encode();req.instruction=('Speak Mandarin Chinese naturally.' if lang=='zh' else ('Speak in a tense storytelling voice.' if 'horror' in ident else 'Speak clearly and naturally.')).encode();req.cfg_scale=1;req.seed=42;req.max_new_tokens=70;req.split_chars=600
  blocks=[];first=None;t=time.perf_counter()
  def callback(p,n,_):
   global first
   if n>0:
    if first is None: print('first PCM',ident,time.perf_counter()-t,flush=True)
    first=first or time.perf_counter()-t;blocks.append(np.ctypeslib.as_array(p,shape=(n,)).copy())
   return 0
  cb=CB(callback);rc=lib.breeze_generate(h,C.byref(req),cb,None)
  if blocks:
   a=np.concatenate(blocks);emit('tts',model='breeze-q4_k',id=ident,lang=lang,reference=txt,spoken=txt,status='ok' if rc==0 else 'error',seconds=time.perf_counter()-t,first_pcm_seconds=first,return_code=rc,possible_cap_reached=len(a)>=req.max_new_tokens*1920-1920,**save('tts-breeze-q4_k-'+ident,a,sr))
  else:emit('tts',model='breeze-q4_k',id=ident,lang=lang,status='error',error=lib.breeze_last_error().decode(errors='replace') if lib.breeze_last_error() else 'empty waveform')
finally:lib.breeze_free(h)
