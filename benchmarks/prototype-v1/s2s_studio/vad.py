from collections import deque
from pathlib import Path
import numpy as np, onnxruntime as ort
import silero_vad
ort.disable_telemetry_events() # No telemetry allowed for local voice input.
class VAD:
    FRAME=512; RATE=16000
    def __init__(self,threshold=.5,end_ms=450,preroll_ms=200,start_ms=250,max_seconds=25):
        self.threshold=threshold;self.end_frames=int(np.ceil(end_ms/32));self.start_frames=int(np.ceil(start_ms/32))
        self.preroll=deque(maxlen=int(np.ceil(preroll_ms/32)));self.max_frames=int(max_seconds*16000/512)
        path=Path(silero_vad.__file__).parent/'data'/'silero_vad.onnx'
        o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
        self.sess=ort.InferenceSession(str(path),sess_options=o,providers=['CPUExecutionProvider'])
        self.reset()
    def reset(self):
        self.state=np.zeros((2,1,128),np.float32);self.context=np.zeros((1,64),np.float32)
        self.buf=np.empty(0,np.float32);self.preroll.clear();self.active=False;self.hit=0;self.silence=0;self.parts=[];self.samples=0;self.last_voice_sample=0
    def probability(self,chunk):
        x=np.concatenate([self.context,chunk.reshape(1,-1)],axis=1)
        y,state=self.sess.run(None,{'input':x,'state':self.state,'sr':np.array(16000,dtype=np.int64)})
        self.state=state;self.context=x[:,-64:];return float(y.item())
    def push(self,pcm):
        pcm=np.asarray(pcm,dtype=np.float32).ravel()
        if not np.isfinite(pcm).all():raise ValueError('nonfinite PCM')
        self.buf=np.concatenate([self.buf,pcm]);events=[]
        while len(self.buf)>=self.FRAME:
            f=self.buf[:self.FRAME];self.buf=self.buf[self.FRAME:];self.samples+=len(f)
            voiced=self.probability(f)>=self.threshold
            if not self.active:
                if voiced:
                    if self.hit==0:self.parts=list(self.preroll)
                    self.parts.append(f.copy());self.hit+=1;self.last_voice_sample=self.samples
                    if self.hit>=self.start_frames:
                        self.active=True;self.silence=0;events.append(('start',self.samples,None))
                else:
                    self.hit=0;self.parts=[];self.preroll.append(f.copy())
            else:
                self.parts.append(f.copy())
                if voiced:self.silence=0;self.last_voice_sample=self.samples
                else:self.silence+=1
                if self.silence>=self.end_frames or len(self.parts)>=self.max_frames:
                    a=np.concatenate(self.parts);events.append(('end',self.last_voice_sample,a))
                    self.active=False;self.hit=0;self.parts=[];self.silence=0;self.preroll.clear()
        return events
