import contextlib,os,threading,numpy as np
from scipy.signal import resample_poly
from fractions import Fraction
@contextlib.contextmanager
def pin(mask):
    prior=None
    if mask and hasattr(os,'sched_getaffinity'):
        prior=os.sched_getaffinity(0);os.sched_setaffinity(0,mask)
    try:yield
    finally:
        if prior:os.sched_setaffinity(0,prior)
class TTS:
    def __init__(self,model,voices,threads=3):
        os.environ['RAYON_NUM_THREADS']=str(threads)
        import ptts
        self.model=ptts.TTS(str(model),device='cpu',lang='en',quant='q8_0',voice_catalog=str(voices),seed=42,temperature=.3)
        self.sample_rate=self.model.sample_rate;self.lock=threading.Lock()
    def stream(self,text,voice,stop,duration_delta=0):
        if not -.2<=duration_delta<=.2:raise ValueError('pacing out of range')
        with self.lock, pin(getattr(self,"affinity",None)):
            if stop.is_set():return
            # ptts 0.10.1 has no duration_delta keyword; implement optional chunk resampling.
            with self.model.stream(text,voice=voice) as audio:
                for pcm in audio:
                    if stop.is_set():break
                    a=np.array(pcm,dtype=np.float32,copy=True)
                    if duration_delta:
                        ratio=Fraction(1+duration_delta).limit_denominator(100)
                        a=resample_poly(a,ratio.numerator,ratio.denominator)
                    yield a
