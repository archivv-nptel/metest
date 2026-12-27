import pathlib,subprocess,soundfile as sf,numpy as np,json,hashlib
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
rows=[]
for lang,fname in [('hin','english-to-hin-complete.wav'),('ben','english-to-ben-resegmented.wav')]:
 src=E/fname;dur=sf.info(src).duration;factor=dur/119.8
 dest=E/f'english-to-{lang}-120s-paced.wav'
 for _ in range(5):
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(src),'-af',f'atempo={factor:.10f}','-ar','16000','-ac','1',str(dest)],check=True)
  a,sr=sf.read(dest,dtype='int16');assert sr==16000
  if len(a)<=1920000:break
  factor*=len(a)/(119.7*sr)
 else:raise RuntimeError('duration adjustment failed')
 pad=1920000-len(a);sf.write(dest,np.pad(a,(0,pad)),sr,subtype='PCM_16')
 assert sf.info(dest).frames==1920000
 rows.append(dict(lang=lang,source=fname,natural_seconds=dur,output=dest.name,output_seconds=120.0,atempo_factor=factor,tail_silence_seconds=pad/sr,sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),note='Pitch-preserving playback retiming, no speech truncated. Native outputs preserved.'))
(E/'paced-outputs.json').write_text(json.dumps(rows,indent=2));print(rows)
