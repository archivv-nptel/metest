"""One active native ASR/TTS pair; no ONNX, no remote inference."""
import gc,threading,time
from dataclasses import dataclass
from pathlib import Path
@dataclass(frozen=True)
class LanguageProfile:
    code:str
    stt_backend:str
    tts_backend:str
REGISTRY={k:LanguageProfile(k,'omni-ctc-bf16' if k in ('hi','bn') else 'cohere-nano-bf16','phonon40' if k in ('en','hi') else 'mms') for k in ('en','hi','bn','es','fr')}
class LanguageRouter:
    def __init__(self,stt_loader,tts_loader):
        self.stt_loader=stt_loader;self.tts_loader=tts_loader;self.active_code=None;self.stt_engine=None;self.tts_engine=None;self.lock=threading.RLock()
    def switch(self,code):
        if code not in REGISTRY:raise ValueError('Unsupported language')
        with self.lock:
            if code==self.active_code:return REGISTRY[code]
            self.active_code=None;self.stt_engine=self.tts_engine=None;gc.collect()
            try:
                self.stt_engine=self.stt_loader(REGISTRY[code]);self.tts_engine=self.tts_loader(REGISTRY[code])
            except BaseException:
                self.stt_engine=self.tts_engine=None;gc.collect();raise
            self.active_code=code
            return REGISTRY[code]

class OmniCTC:
    def __init__(self,path,threads=6):
        import torch
        from transformers import AutoModelForCTC,AutoProcessor
        self.torch=torch;torch.set_num_threads(threads)
        self.proc=AutoProcessor.from_pretrained(path,local_files_only=True)
        self.model=AutoModelForCTC.from_pretrained(path,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
    def transcribe(self,a,stop):
        import numpy as np
        a=np.asarray(a,dtype=np.float32)
        if a.ndim!=1 or not 0<len(a)<=480000 or not np.isfinite(a).all():raise ValueError('Invalid PCM')
        if stop.is_set():return ''
        with self.torch.inference_mode():
            z=self.proc(a,sampling_rate=16000,return_tensors='pt').to('cpu',dtype=self.torch.bfloat16)
            r=self.proc.batch_decode(self.model(**z).logits.argmax(-1),skip_special_tokens=True)[0]
        return '' if stop.is_set() else r
class LanguageTTS:
    sample_rate=24000
    def __init__(self,model_path,profile,voices=None):
        self.profile=profile
        if profile.tts_backend=='phonon40':
            import ptts
            kw=dict(lang=profile.code,device='cpu',quant='q8_0',seed=42,temperature=.3)
            if voices:kw['voice_catalog']=str(voices)
            self.mod=ptts.TTS(str(model_path),**kw)
        else:
            import torch
            from transformers import AutoTokenizer,VitsModel
            self.torch=torch;self.tok=AutoTokenizer.from_pretrained(model_path,local_files_only=True);self.mod=VitsModel.from_pretrained(model_path,local_files_only=True).eval()
    def stream(self,text,voice,stop):
        import numpy as np
        from scipy.signal import resample_poly
        from math import gcd
        if stop.is_set():return
        if self.profile.tts_backend=='phonon40':
            kw={'voice':voice} if self.profile.code=='en' else {}
            with self.mod.stream(text,**kw) as s:
                for pcm in s:
                    if stop.is_set():break
                    yield np.asarray(pcm,dtype=np.float32).copy()
        else:
            with self.torch.inference_mode():
                self.torch.manual_seed(42);pcm=self.mod(**self.tok(text,return_tensors='pt')).waveform[0].float().numpy()
            sr=self.mod.config.sampling_rate;g=gcd(sr,24000);pcm=resample_poly(pcm,24000//g,sr//g)
            if not np.isfinite(pcm).all():raise ValueError('Invalid PCM')
            for i in range(0,len(pcm),1920):
                if stop.is_set():break
                yield pcm[i:i+1920]
def make_router(asr_root,multilingual,threads=6):
    from .stt_engine import STT
    asr_root=Path(asr_root);multilingual=Path(multilingual)
    def stt(p):
        if p.stt_backend=='omni-ctc-bf16':return OmniCTC(multilingual/'omni-ctc-300m',threads)
        return STT(asr_root/'nano-model',threads,language=p.code)
    def tts(p):
        if p.code=='en':return LanguageTTS(asr_root/'phonon40/model',p,asr_root/'complex-english/voices')
        if p.code=='hi':return LanguageTTS(multilingual/'phonon-hi',p)
        return LanguageTTS(multilingual/('mms-'+{'bn':'ben','es':'spa','fr':'fra'}[p.code]),p)
    return LanguageRouter(stt,tts)
