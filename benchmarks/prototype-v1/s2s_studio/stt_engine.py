import numpy as np,threading
from pathlib import Path
class STT:
    def __init__(self, model, threads=6, backend='bf16',onnx_dir=None):
        import torch
        from transformers import AutoProcessor,AutoModelForSpeechSeq2Seq
        self.torch=torch; torch.set_num_threads(threads)
        try:torch.set_num_interop_threads(1)
        except RuntimeError:pass
        self.p=AutoProcessor.from_pretrained(model,local_files_only=True)
        self.backend=backend;self.lock=threading.Lock()
        if backend=='q4-onnx':
            from .onnx_engine import Q4
            self.m=Q4(self.p,onnx_dir,threads)
        else:self.m=AutoModelForSpeechSeq2Seq.from_pretrained(model,dtype=torch.bfloat16,device_map={'':'cpu'},local_files_only=True).eval()
    def transcribe(self,a,stop):
        a=np.asarray(a,dtype=np.float32)
        if a.ndim!=1 or not 0<len(a)<=30*16000 or not np.isfinite(a).all():raise ValueError('Expected nonempty finite mono 16 kHz, <=30 s')
        with self.lock:
            if stop.is_set():return ''
            if self.backend=='q4-onnx':return self.m.transcribe(a,max_tokens=128,stop=stop)
            from transformers import StoppingCriteria,StoppingCriteriaList
            class Stop(StoppingCriteria):
                def __call__(self,input_ids,scores,**kw):return stop.is_set()
            with self.torch.inference_mode():
                x=self.p.apply_transcription_request(a,language='en',transcript_mode='clean').to(self.m.device,dtype=self.m.dtype)
                y=self.m.generate(**x,num_beams=1,max_new_tokens=128,stopping_criteria=StoppingCriteriaList([Stop()]))
                return self.p.decode(y,skip_special_tokens=True,audio_chunk_index=x['audio_chunk_index'])[0].strip()
