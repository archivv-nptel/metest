import os,pathlib,json,time,hashlib,subprocess
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',RAYON_NUM_THREADS='4')
import numpy as np,soundfile as sf,ptts
from scipy.signal import resample_poly
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence';E.mkdir(exist_ok=True);R=D.parent
texts=[
"At twenty minutes past midnight, the research station received a signal that was not supposed to exist. The observatory had been abandoned for nearly forty years. The receiver was disconnected, and the nearest road had collapsed in the winter flood.",
"Yet the signal returned every seventeen seconds, precisely on schedule. Doctor Elena Voss asked her assistant to compare the waveform with the previous night's recordings. They found a narrow spectral peak near eleven kilohertz. It was too stable to be accidental.",
"Elena explained that a Fourier transform separates a time-domain signal into frequency components, much as a prism separates white light into a spectrum. A repeating impulse creates a distinctive sequence of harmonics. A change in phase can alter the pattern.",
"The amplitude increased whenever someone spoke inside the control room. They switched off the microphones and repeated the experiment. Nothing changed. They isolated the battery and removed the antenna cable, yet the spectral peak was still visible on the screen.",
"A careful scientist investigates measurement artifacts, faulty shielding, and electromagnetic coupling before proposing an extraordinary explanation. The tolerance of the reference instrument was zero point zero zero three millimeters, not zero point zero three millimeters. The ninety-ninth measurement was recorded.",
"Suddenly the monitor displayed a timestamp dated forty years earlier. A message appeared beneath it, written in plain English: please do not repeat the experiment. Elena asked her assistant if he had typed the message. He shook his head.",
"The clock reached twelve forty-three, then jumped backward by one minute. The thermometer reported a temperature below absolute zero. That reading was physically impossible under the stated conditions. The obvious conclusion was to check whether the instrument had failed.",
"Now please answer my question. What scientific tool did Elena use to examine the signal, what was the exact tolerance, and why should she check the thermometer before claiming a supernatural event? Give a short, factual answer, and preserve the decimal value."
]
t0=time.perf_counter();m=ptts.TTS(str(R/'asr-benchmark/phonon40/model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(R/'asr-benchmark/complex-english/voices'),seed=42,temperature=.3)
clips=[];rows=[]
for i,txt in enumerate(texts,1):
 t=time.perf_counter();fname=f'raw-en-{i:02d}.wav';m.save(str(E/fname),txt,voice='Easton',seed=42+i)
 a,sr=sf.read(E/fname,dtype='float32');assert sr==24000 and a.ndim==1 and np.isfinite(a).all();clips.append(a);rows.append(dict(chunk=i,reference=txt,raw_seconds=len(a)/sr,tts_seconds=time.perf_counter()-t))
 print('source',i,len(a)/sr,flush=True)
# Generate the complete target duration without dropping words. Use uniform atempo only if
# total source duration requires it, then pad remaining samples; preserve segment boundaries.
total=sum(len(a)/24000 for a in clips); target_speech=117.6
factor=total/target_speech
assert .7<=factor<=1.45, factor
parts=[];pos=0
for i,(a,r) in enumerate(zip(clips,rows),1):
 p=E/f'en-{i:02d}.wav';subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(E/f'raw-en-{i:02d}.wav'),'-af',f'atempo={factor:.10f}','-ar','16000','-ac','1',str(p)],check=True)
 a,sr=sf.read(p,dtype='float32');assert sr==16000
 r.update(audio=p.name,source_seconds=len(a)/16000,start_seconds=pos/16000,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 parts.append(a);pos+=len(a)
 if i<len(clips):parts.append(np.zeros(3200,np.float32));pos+=3200
joined=np.concatenate(parts)
if len(joined)>1920000:raise RuntimeError(f'source duration exceeded 120s: {len(joined)}; adjust target speech')
padding=1920000-len(joined);joined=np.pad(joined,(0,padding))
sf.write(E/'english-input-120s.wav',joined,16000,subtype='PCM_16');assert sf.info(E/'english-input-120s.wav').frames==1920000
(E/'source.json').write_text(json.dumps(dict(chunks=rows,input_seconds=120.0,raw_speech_seconds=total,tempo_factor=factor,interchunk_silence_seconds=.2,final_silence_seconds=padding/16000,tts_total_seconds=time.perf_counter()-t0,source_audio_sha256=hashlib.sha256((E/'english-input-120s.wav').read_bytes()).hexdigest()),ensure_ascii=False,indent=2))
print('INPUT COMPLETE',total,factor,padding/16000,flush=True)
