import os,time,json,pathlib,hashlib,re
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false');import torch,numpy as np,soundfile as sf
from transformers import AutoTokenizer,VitsModel,AutoProcessor
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;W=D.parent.parent;txt=(D/'mms-bengali-story.txt').read_text().strip();loc=W/'s2s-studio/multilingual/models/mms-ben';torch.set_num_threads(4);torch.set_num_interop_threads(1);t=time.perf_counter();tok=AutoTokenizer.from_pretrained(loc,local_files_only=True);m=VitsModel.from_pretrained(loc,local_files_only=True).eval();sr=m.config.sampling_rate;load=time.perf_counter()-t;parts=[q.strip() for q in re.split(r'(?<=।)\s+',txt) if q.strip()];assert ''.join(''.join(q.split()) for q in parts)==''.join(txt.split());out=[];times=[];torch.manual_seed(42)
with torch.inference_mode():
 for s in parts:
  st=time.perf_counter();x=tok(s,return_tensors='pt');a=m(**x).waveform.squeeze().cpu().numpy().astype(np.float32);dt=time.perf_counter()-st;assert len(a)>0 and np.isfinite(a).all();out.append(a);times.append(dt);print(len(out),dt,len(a)/sr,flush=True)
a=np.concatenate([v for i,q in enumerate(out) for v in ([q,np.zeros(int(.10*sr),np.float32)] if i+1<len(out) else [q])]);f=D/'mms-bengali-long-story.wav';sf.write(f,a,sr,subtype='PCM_16');r={'name':'mms-ben','language':'bn','audio_s':len(a)/sr,'tts_s':sum(times),'load_s':load,'sample_rate':sr,'parts':len(parts),'ref':txt,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()};(D/'mms-ben-long.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print({k:v for k,v in r.items() if k!='ref'})
