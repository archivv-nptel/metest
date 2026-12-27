import pathlib,json,wave,hashlib,subprocess,statistics,zipfile,csv
D=pathlib.Path(__file__).parent;O=D/'results'/'streaming-english';L=O/'results.jsonl';rows=sorted([r for r in map(json.loads,L.read_text().splitlines()) if r.get('status')=='ok'],key=lambda r:int(r['id'].rsplit('-',1)[1]));assert len(rows)==8 and all(r['finished'] for r in rows)
n=O/'Streaming-English-to-English-native-long.wav';q=O/'Streaming-English-to-English-120s.wav';w=wave.open(str(n),'wb');w.setparams((1,2,16000,0,'NONE','not compressed'))
for i,r in enumerate(rows):
 f=O/r['output_audio'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256_output'];x=wave.open(str(f));assert x.getframerate()==16000 and x.getnchannels()==1;w.writeframes(x.readframes(x.getnframes()));x.close()
 if i<len(rows)-1:w.writeframes(b'\0'*6400)
w.close();x=wave.open(str(n));d=x.getnframes()/16000;x.close();tempo=d/120;temp=q.with_suffix('.tmp.wav')
for _ in range(4):
 subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-i',str(n),'-af',f'atempo={tempo:.12f}','-ar','16000','-ac','1','-c:a','pcm_s16le',str(temp)],check=True)
 x=wave.open(str(temp));length=x.getnframes();b=x.readframes(length);x.close()
 if length<=1920000 and 1920000-length<32000:break
 tempo*=length/1920000*1.001
assert length<=1920000 and 1920000-length<32000;w=wave.open(str(q),'wb');w.setparams((1,2,16000,0,'NONE','not compressed'));w.writeframes(b+b'\0'*(2*(1920000-length)));w.close();temp.unlink()
s=dict(native_duration=d,inference_seconds=sum(r['inference_seconds'] for r in rows),median_first_audio_compute_s=statistics.median(r['first_audio_compute_s'] for r in rows),median_first_audio_source_s=statistics.median(r['first_audio_source_s'] for r in rows),early_audio_count=sum(r['first_audio_source_s']<r['seconds'] for r in rows),exact120_sha256=hashlib.sha256(q.read_bytes()).hexdigest(),peak_rss_mib=max(r['peak_rss_mib'] for r in rows));(O/'Streaming-English-summary.json').write_text(json.dumps(s,indent=2));print(s)
with (O/'Streaming-English-exact-turns.csv').open('w',encoding='utf-8-sig',newline='') as f:
 keys=list(rows[0]);keys.remove('events');w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(rows)
with zipfile.ZipFile(O/'Streaming-English-full-evidence.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 for f in sorted(O.iterdir()):
  if f.is_file() and f.suffix in ['.wav','.json','.jsonl','.csv']:z.write(f,f.name)
 for f in [D/'run_streaming.py',D/'streaming_english_report.py',D/'download_streaming.py',D/'convert_streaming_bf16.py']:z.write(f,'scripts/'+f.name)
with zipfile.ZipFile(O/'Streaming-English-full-evidence.zip') as z:assert z.testzip() is None
