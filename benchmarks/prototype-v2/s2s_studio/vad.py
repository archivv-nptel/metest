from collections import deque
from pathlib import Path
import numpy as np, importlib.util, torch
class NativeSilero(torch.nn.Module):
    """Torch eager port of the installed Silero tinygrad reference, same 16k safetensors."""
    def __init__(self):
        super().__init__();nn=torch.nn
        self.stft_conv=nn.Conv1d(1,258,256,stride=128,bias=False)
        self.conv1=nn.Conv1d(129,128,3,padding=1);self.conv2=nn.Conv1d(128,64,3,stride=2,padding=1)
        self.conv3=nn.Conv1d(64,64,3,stride=2,padding=1);self.conv4=nn.Conv1d(64,128,3,padding=1)
        self.lstm_cell=nn.LSTMCell(128,128);self.final_conv=nn.Conv1d(128,1,1)
        from safetensors.torch import load_file
        path=Path(importlib.util.find_spec('silero_vad').origin).parent/'data'/'silero_vad_16k.safetensors'
        self.load_state_dict(load_file(str(path)),strict=True);self.eval();self.reset_states()
    def reset_states(self):
        self.state=None;self.context=torch.zeros((1,64))
    def forward(self,chunk,sr):
        import torch.nn.functional as F
        if sr!=16000 or chunk.numel()!=512:raise ValueError('expected 16k 512-frame')
        x=torch.cat((self.context,chunk.reshape(1,-1)),dim=1);self.context=x[:,-64:].clone()
        z=self.stft_conv(F.pad(x.unsqueeze(1),(0,64),mode='reflect'))
        z=(z[:,:129,:].square()+z[:,129:,:].square()).sqrt()
        z=self.conv1(z).relu();z=self.conv2(z).relu();z=self.conv3(z).relu();z=self.conv4(z).relu().squeeze(-1)
        h,c=self.lstm_cell(z,self.state);self.state=(h,c)
        return self.final_conv(h.unsqueeze(-1).relu()).sigmoid().mean(dim=-1)
class VAD:
    FRAME=512; RATE=16000
    def __init__(self,threshold=.5,end_ms=450,preroll_ms=200,start_ms=250,max_seconds=25):
        self.threshold=threshold;self.end_frames=int(np.ceil(end_ms/32));self.start_frames=int(np.ceil(start_ms/32))
        self.preroll=deque(maxlen=int(np.ceil(preroll_ms/32)));self.max_frames=int(max_seconds*16000/512)
        self.model=NativeSilero()
        self.reset()
    def reset(self):
        self.model.reset_states()
        self.buf=np.empty(0,np.float32);self.preroll.clear();self.active=False;self.hit=0;self.silence=0;self.parts=[];self.samples=0;self.last_voice_sample=0
    def probability(self,chunk):
        with torch.inference_mode():return float(self.model(torch.from_numpy(chunk.copy()),16000).item())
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
