import os, sys, json, time, pathlib, resource, hashlib, ctypes as C
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false', RAYON_NUM_THREADS='4', BREEZE_TE_THREADS='4')
import numpy as np, soundfile as sf
D=pathlib.Path(__file__).resolve().parent
ROOT=D.parent
OUT=D/'evidence'; OUT.mkdir(exist_ok=True)
CASES=[
 ('greeting','en','Hello! It is good to hear your voice again.','Speak clearly and naturally, warm and friendly.',1,90),
 ('precision','en','The tolerance is 0.003 millimeters, not 0.03 millimeters. Check the ninety-ninth result.','Clear, precise scientific narration.',1,120),
 ('horror','en','The last train had left Blackthorn Station, but Nora could still hear footsteps beneath the platform.','A tense, quiet storyteller, with restrained fear.',1,150),
 ('technical','en','A transformer does not process every token independently. Self-attention computes interactions between query and key vectors.','A patient, articulate technical teacher.',1,150),
 ('mandarin','zh','你好，很高兴再次听到你的声音。今天我们来学习人工智能。','Speak Mandarin Chinese naturally and clearly.',1,150),
 ('guided','en','(sigh) The door is locked. (laugh) Well, that changes everything.','Start with a disappointed sigh, then switch to amused relief.',2.5,120),
 ('clone','en','Your next appointment starts at half past three.','Speak clearly and warmly.',1,120),
 ('precision-spoken','en','The tolerance is zero point zero zero three millimeters, not zero point zero three millimeters. Check the ninety-ninth result.','Clear, precise scientific narration.',1,220),
 ('hindi-probe','hi','नमस्ते, आज मौसम कैसा है?','Speak Hindi naturally.',1,90),
 ('bengali-probe','bn','নমস্কার, আজ আবহাওয়া কেমন আছে?','Speak Bengali naturally.',1,90),
]
def log(file,row):
    with (OUT/file).open('a',encoding='utf8') as f: f.write(json.dumps(row,ensure_ascii=False)+'\n'); f.flush(); os.fsync(f.fileno())
    print(json.dumps({k:v for k,v in row.items() if k!='chunk_times'},ensure_ascii=False),flush=True)
def metrics(a,sr):
    return dict(audio_seconds=len(a)/sr, peak=float(np.max(np.abs(a))) if len(a) else 0.0,
                rms=float(np.sqrt(np.mean(a*a))) if len(a) else 0.0,
                clipping_pct=float(np.mean(np.abs(a)>=.999)*100) if len(a) else 0,
                finite=bool(np.isfinite(a).all()))
def write(model,case,a,sr,start,first,chunks,**extra):
    ident,lang,text,instr,cfg,cap=case
    p=OUT/f'{model}-{ident}.wav'
    assert np.isfinite(a).all()
    sf.write(p,a,sr,subtype='PCM_16')
    elapsed=time.perf_counter()-start
    data=dict(model=model,id=ident,lang=lang,text=text,instruction=instr,cfg=cfg,cap_frames=cap,
              status='ok' if len(a) else 'empty',audio=p.name,sample_rate=sr,tts_seconds=elapsed,
              first_audio_seconds=first-start if first is not None else None,chunk_count=len(chunks),
              peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,chunk_times=chunks,
              sha256=hashlib.sha256(p.read_bytes()).hexdigest(),**metrics(a,sr),**extra)
    data['rtfx']=data['audio_seconds']/elapsed
    log('results.jsonl',data)
def phonon():
    import ptts
    model=ROOT/'asr-benchmark/phonon40/model'
    t=time.perf_counter()
    m=ptts.TTS(str(model),device='cpu',lang='en',quant='q8_0',voice_catalog=str(ROOT/'asr-benchmark/complex-english/voices'),seed=42,temperature=.3)
    log('load.jsonl',dict(model='phonon40',load_seconds=time.perf_counter()-t,sample_rate=m.sample_rate))
    for case in ([c for c in CASES if c[0] in set(sys.argv[2:])] if len(sys.argv)>2 else CASES[:4]):
        print('START Phonon',case[0],flush=True)
        chunks=[]; blocks=[]; first=None; t=time.perf_counter()
        with m.stream(case[2],voice='Easton') as stream:
            for pcm in stream:
                b=np.array(pcm,dtype=np.float32,copy=True)
                if len(b):
                    now=time.perf_counter();first=first or now
                    blocks.append(b); chunks.append([now-t,len(b)])
        a=np.concatenate(blocks) if blocks else np.zeros(0,np.float32)
        write('phonon40',case,a,m.sample_rate,t,first,chunks,voice='Easton',note='instruction not supplied: fixed Phonon voice')
class Request(C.Structure):
    _fields_=[('text',C.c_char_p),('instruction',C.c_char_p),('ref_text',C.c_char_p),
              ('ref_audio',C.POINTER(C.c_float)),('ref_audio_len',C.c_int),('cfg_scale',C.c_float),
              ('seed',C.c_int),('max_new_tokens',C.c_int),('split_chars',C.c_int),
              ('temperature',C.c_float),('top_k',C.c_int),('top_p',C.c_float),('repetition_penalty',C.c_float)]
CB=C.CFUNCTYPE(C.c_int,C.POINTER(C.c_float),C.c_int,C.c_void_p)
def breeze():
    lib=C.CDLL(str(next((D/'runtime').glob('*/libbreeze.so'))))
    lib.breeze_init.argtypes=[C.c_char_p,C.c_int]; lib.breeze_init.restype=C.c_void_p
    lib.breeze_free.argtypes=[C.c_void_p]; lib.breeze_free.restype=None
    lib.breeze_sample_rate.argtypes=[C.c_void_p];lib.breeze_sample_rate.restype=C.c_int
    lib.breeze_generate.argtypes=[C.c_void_p,C.POINTER(Request),CB,C.c_void_p];lib.breeze_generate.restype=C.c_int
    lib.breeze_last_error.restype=C.c_char_p
    path='/tmp/breeze-benchmark/model.gguf'
    t=time.perf_counter(); h=lib.breeze_init(path.encode(),0)
    if not h: raise RuntimeError(lib.breeze_last_error())
    sr=lib.breeze_sample_rate(h); assert sr==24000
    log('load.jsonl',dict(model='breeze-q4_k',load_seconds=time.perf_counter()-t,sample_rate=sr,peak_rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
    try:
        selected=set(sys.argv[2:])
        for case in CASES:
            ident,lang,txt,instr,cfg,cap=case
            if selected and ident not in selected:continue
            print('START Breeze',ident,flush=True)
            ref=None; req=Request(); req.text=txt.encode();req.instruction=instr.encode();req.cfg_scale=cfg;req.seed=42;req.max_new_tokens=cap;req.split_chars=600
            if ident=='clone':
                ref,rate=sf.read(OUT/'phonon40-greeting.wav',dtype='float32');assert rate==sr
                ref=np.ascontiguousarray(ref);req.ref_audio=ref.ctypes.data_as(C.POINTER(C.c_float));req.ref_audio_len=len(ref);req.ref_text=CASES[0][2].encode()
            blocks=[];chunks=[];first=None;t=time.perf_counter()
            def callback(p,n,_):
                nonlocal first
                if n>0:
                    now=time.perf_counter(); first=first or now; blocks.append(np.ctypeslib.as_array(p,shape=(n,)).copy());chunks.append([now-t,n])
                    if len(chunks)==1: print('FIRST AUDIO',ident,now-t,n,flush=True)
                return 0
            cb=CB(callback); rc=lib.breeze_generate(h,C.byref(req),cb,None)
            a=np.concatenate(blocks) if blocks else np.zeros(0,np.float32)
            write('breeze-q4_k',case,a,sr,t,first,chunks,return_code=rc,error=lib.breeze_last_error().decode(errors='replace') if rc and lib.breeze_last_error() else None,possible_cap_reached=len(a)>=cap*1920-1920)
    finally:lib.breeze_free(h)
if __name__=='__main__':
    (phonon if sys.argv[1]=='phonon' else breeze)()
