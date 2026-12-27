import pathlib,json,os,time,hashlib,subprocess
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',RAYON_NUM_THREADS='4',HF_HUB_DISABLE_TELEMETRY='1')
import ptts,numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=pathlib.Path(__file__).parent; R=D.parent; I=D/'input';I.mkdir(exist_ok=True)
# Matched 2-turn conversation for all direct-speech target languages, with names, times and numbers.
turns=[('teacher','Good morning, Ravi. Can you meet me at the library at seven fifteen?'),('student','Yes, I will bring three books. Please wait near the main entrance.')]
m=ptts.TTS(str(R/'asr-benchmark/phonon40/model'),device='cpu',lang='en',quant='q8_0',voice_catalog=str(R/'asr-benchmark/complex-english/voices'),seed=42,temperature=.3)
rows=[]
for i,(role,txt) in enumerate(turns,1):
 raw=I/f'en-dialogue-{i}-raw.wav';out=I/f'en-dialogue-{i}.wav';t=time.perf_counter();m.save(str(raw),txt,voice='Zoey' if role=='teacher' else 'Easton',seed=42+i);s=time.perf_counter()-t
 a,sr=sf.read(raw,dtype='float32');a=resample_poly(a,16000,24000);sf.write(out,a,16000,subtype='PCM_16');rows.append(dict(id=f'en-dialogue-{i}',source_lang='eng',role=role,reference=txt,audio=out.name,seconds=len(a)/16000,tts_seconds=s,sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 print(rows[-1],flush=True)
parts=[]
for r in rows:parts.extend([sf.read(I/r['audio'],dtype='float32')[0],np.zeros(4800,np.float32)])
sf.write(I/'english-dialogue.wav',np.concatenate(parts[:-1]),16000,subtype='PCM_16')
# Native Hindi and Bengali input turns from original separate local TTS conversation.
refs={'hin':['नमस्ते, मेरा नाम आरव है और मेरा पसंदीदा रंग नीला है।','समझाइए कि बारिश कैसे होती है।','मेरा नाम और पसंदीदा रंग क्या था?'],'ben':['নমস্কার, আমার নাম আরিফ আর আমার প্রিয় রং নীল।','বৃষ্টি কীভাবে হয় সহজ করে বুঝিয়ে বলুন।','আমার নাম আর প্রিয় রং কী ছিল?']}
for lang,ls in refs.items():
 for i,txt in enumerate(ls,1):
  source=R/'s2s-studio/multilingual/evidence'/f'{"hi" if lang=="hin" else "bn"}-{i}-input.wav';out=I/f'{lang}-native-{i}.wav';subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(source),'-ar','16000','-ac','1',str(out)],check=True);dur=sf.info(out).duration;rows.append(dict(id=f'{lang}-native-{i}',source_lang=lang,role='user',reference=txt,audio=out.name,seconds=dur,sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
(I/'manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));print('INPUT VERIFIED',len(rows),flush=True)
