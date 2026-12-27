import pathlib,subprocess,wave,json,csv,hashlib,math
D=pathlib.Path(__file__).resolve().parent;W=D.parent;O=D/'deliver/120s';O.mkdir(exist_ok=True,parents=True);items=json.loads((D/'two-minute-inputs.json').read_text());rows=[]
labels={'omni':'OmniVoice-Q8','ming':'Ming-0.5B-Q8','qwen06':'Qwen3-TTS-0.6B-Q8','qwen17':'Qwen3-TTS-1.7B-Q8','breeze':'Breeze-TTS2-Q4','phonon31':'Phonon-31M-Q8','phonon40':'Phonon-40M-Q8','tiny-voca':'Tiny-Voca-4.5M','sano-heart':'sano-heart-888k','sano-nano':'sano-heart-nano-104k','sano-26k':'sano-26k','libra':'Libra-TTS-0.3B'}
for q in items:
 f=W/q['file'];assert f.is_file(),f;native=q['native_audio_s'];duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(f)],text=True));assert abs(duration-native)<.25,(f,duration,native)
 out=O/(labels[q['name']]+'-120s-time-adjusted.wav');tempo=duration/120;assert .5<=tempo<=2
 subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-i',str(f),'-af',f'atempo={tempo:.12f},apad,atrim=duration=120','-ar','24000','-ac','1','-c:a','pcm_s16le',str(out)],check=True)
 with wave.open(str(out)) as a:assert a.getnframes()==2_880_000 and a.getframerate()==24000
 rows.append({'model':labels[q['name']],'native_audio_s':native,'measured_tts_s':q['tts_s'],'realtime_speed_x':native/q['tts_s'],'estimated_120s_s':120*q['tts_s']/native,'long_readback_WER_pct':q['wer'],'listening_copy_s':120.0,'tempo_factor':tempo,'filename':out.name,'source_file':q['file'],'source_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'copy_sha256':hashlib.sha256(out.read_bytes()).hexdigest()});print(out.name,native,q['tts_s'],round(120*q['tts_s']/native,3),flush=True)
with (O/'all-tts-120s-timings.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
