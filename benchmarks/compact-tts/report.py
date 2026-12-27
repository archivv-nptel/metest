import csv,json,html, pathlib, collections,hashlib,statistics,zipfile,subprocess,os
D=pathlib.Path(__file__).resolve().parent; W=D/'wav'; F=D/'deliver';F.mkdir(exist_ok=True)
rows={}; errors=[]; loads=[]; readback={}
for f in D.glob('*.jsonl'):
 for l in f.read_text().splitlines():
  r=json.loads(l)
  if r.get('status')=='error':errors.append(r)
  if r.get('stage') in ('load','voice-load'):loads.append(r)
  if r.get('status')=='ok':
   if r['stage']=='tts':rows[r['file']]=r
   elif r['stage']=='readback':readback[r['file']]=r
cases=json.loads((D/'cases.json').read_text()); idx={r['id']:i for i,r in enumerate(cases)}
models={'tiny-voca':'Tiny-Voca 4.537M (F2/M2)','sano-heart':'sanoTTS heart 888k + hfc-nano dialogue','sano-nano':'sanoTTS heart-nano 104k + hfc-nano dialogue','sano-26k':'sanoTTS en-hfc-26k (26,435; single voice)','sano-native':'sanoTTS native nano (Hindi/Bengali/Mandarin)','libra':'Libra-TTS 307M + 114M codec, native PyTorch CPU','phonon40':'Phonon 40M Q8 (prior exact EN baseline/new HI)'}
order={k:i for i,k in enumerate(models)};RR=[]
for f,r in sorted(rows.items(),key=lambda x:(order[x[1]['model']],idx[x[1]['id']])):
 p=W/f;assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']; a=readback.get(f,{})
 RR.append({'model':r['model'],'label':models[r['model']],'case':r['id'],'suite':'micro' if r['id'].startswith('quick-') else 'full','language':r['lang'],'voices':'; '.join(dict.fromkeys(x['voice'] for x in r.get('parts',[]))) or r.get('voice',''),'duration_s':round(r['duration'],5),'tts_s':round(r['elapsed'],5),'rt_speed':round(r['duration']/r['elapsed'],4),'peak_rss_mib':r.get('peak_rss_mib'),'asr':a.get('recognizer'),'asr_s':a.get('seconds'),'metric':a.get('metric'),'errors':a.get('errors'),'ref_units':a.get('ref_units'),'error_pct':round(a['rate']*100,3) if 'rate' in a else None,'reference':r['reference'],'readback':a.get('transcript','N/A'),'historical_baseline':r.get('previous_baseline',False),'wav_file':f,'sha256':r['sha256']})
with (F/'compact-tts-results.csv').open('w',encoding='utf-8-sig',newline='') as o:
 wr=csv.DictWriter(o,fieldnames=list(RR[0]));wr.writeheader();wr.writerows(RR)
groups=collections.defaultdict(list)
for r in RR:groups[(r['model'],r['language'],r['suite'])].append(r)
summ=[]
for (m,lang,suite),rs in groups.items():
 dur=sum(r['duration_s'] for r in rs);elapsed=sum(r['tts_s'] for r in rs);score=[r for r in rs if r['errors'] is not None];errs=sum(x['errors'] for x in score);refs=sum(x['ref_units'] for x in score)
 summ.append({'model':m,'language':lang,'suite':suite,'clips':len(rs),'scored':len(score),'audio_s':round(dur,3),'tts_s':round(elapsed,3),'speed_x':round(dur/elapsed,3),'error_pct':round(100*errs/refs,3) if refs else None,'errors':errs,'ref_units':refs,'peak_rss_mib':max((r['peak_rss_mib'] or 0 for r in rs)) or None})
(F/'summary.json').write_text(json.dumps(summ,indent=2));print(json.dumps(summ,indent=2))
e=html.escape
def fmt(v):return 'N/A' if v is None or v=='' else e(str(v))
def table(headers,rs):return '<table><thead><tr>'+''.join(f'<th>{e(h)}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{fmt(v)}</td>' for v in r)+'</tr>' for r in rs)+'</tbody></table>'
head='''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Compact TTS local comparison</title><style>body{margin:0;background:#f5f7fa;color:#172232;font:16px/1.5 system-ui}main{max-width:1150px;margin:auto;padding:36px}h1{font-size:35px;margin-bottom:0}h2{margin-top:36px;border-bottom:2px solid #c4d1e3;padding-bottom:7px}.muted{color:#57667c}.panel{background:white;border:1px solid #d7dfe9;border-radius:12px;padding:18px;overflow:auto;margin:12px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:9px;border-bottom:1px solid #dbe2ec;text-align:left;vertical-align:top}th{background:#e1eaf7}tbody tr:nth-child(even){background:#f7faff}pre{white-space:pre-wrap;font:14px/1.5 system-ui;overflow-wrap:anywhere}details{background:white;border:1px solid #d7dfe9;border-radius:9px;padding:14px;margin:10px 0}summary{font-weight:650;cursor:pointer}a{color:#1857a4}code{overflow-wrap:anywhere} .warn{border-left:4px solid #ca7d16;padding:8px 13px;background:#fff7e6}</style><main><h1>Compact local TTS benchmark</h1><p class=muted>December 27, 2026 IST · CPU-only · matched original speech · reproducibility evidence</p>'''
body=f'<div class=panel><b>{len(RR)} audio outputs verified by SHA-256; {len(readback)} scored readbacks.</b><p>Eight exact English input cases from the earlier Phonon benchmark: horror, sinister speech, AI engineering, science, invoices and decimals, rare names, two-speaker dialogue, long story. Six new native-language cases: two each for Hindi, Bengali, Mandarin. Four additional matched short utterances use the same exact text across compatible TTS models. Libra native CPU long attempt was interrupted after about three minutes without a complete waveform, so Libra is compared on matched micro cases only. Unsupported languages excluded rather than treated as failures.</p></div>'
body+='<h2>Measured speed and intelligibility</h2><div class=panel>'+table(['Model / profile','Language','Suite','Clips','Scored','Audio seconds','TTS seconds','Real-time ×','WER/CER %','Errors / units','Peak RSS MiB'],[[models[x['model']],x['language'],x['suite'],x['clips'],x['scored'],x['audio_s'],x['tts_s'],x['speed_x'],x['error_pct'],f"{x['errors']}/{x['ref_units']}",x['peak_rss_mib']] for x in summ])+'</div>'
body+='<p class=warn>WER (English) / CER (Hindi/Bengali/Mandarin) are strict normalized ASR readbacks, not human ratings or isolated TTS errors. The Cohere Nano and OmniASR proxies can introduce transcription errors. Formatting, abbreviations, and numbers count as edits; inspect semantic detail. No human naturalness score or physical playback test. In the micro tests, the automatic OmniASR readback chose the wrong script for the short Libra Hindi and sano Bengali greetings; 100% strict CER is a diagnostic mismatch, not proof that the spoken words themselves are all wrong. TTS speeds exclude model loading except the first native Phonon call; previous eight exact English Phonon timings are historical, micro-case timing is newly measured. Tiny uses four threads; successful Libra uses one thread with adapted FP32 decoder; sano English uses one on full tests and the micro and Hindi/Bengali runs use four (OpenBLAS fixed to one) while Mandarin initial full uses one. Long text is split into spoken segments. sano-26k has only three full matching cases; do not compare its pooled WER directly to eight-case WER.</p>'
body+='<h2>Checkpoints and language support</h2><div class=panel>'+table(['Model','Publisher / runtime','Model facts','Tested languages'],[['Tiny-Voca','n4ze3m/tiny-voca / PyTorch','4,537,291 params; official checkpoint 18,209,221 bytes; verified matching dizione frontend; F2/M2','en'],['sanoTTS','ampixa/sanoTTS / NumPy + Piper or bundled G2P','heart 888,097; nano 104,215; hfc 110,143; tiny 26,435; hi 109,630; bn 110,143; zh 104,842. Weight bytes and hashes in evidence.','en hi bn zh'],['Libra-TTS','Ekam/Libra-TTS / native PyTorch eager CPU','307,149,568 talker/predictor + 114,037,953 codec parameters, 987,821,288 native safetensors bytes; BF16 model, original FP16 codec tensors promoted exactly to FP32 with convolution layout preserved; 16 languages; 8 voices','en hi bn zh'],['Phonon 40M','Gradium / ptts Q8','74,553,568 bytes per language checkpoint; English previous baseline and separate Hindi checkpoint','en hi'],['LIVoice-Simul 0.6B','Tencent / model access check','English↔Chinese only; exact Hugging Face repository API returned HTTP 401; no public 0.6B weight file available to this environment. No test output.','none']])+'</div>'
body+='<p>Official sources: <a href="https://huggingface.co/n4ze3m/tiny-voca">Tiny-Voca</a> · <a href="https://huggingface.co/ampixa/sanoTTS">sanoTTS</a> · <a href="https://huggingface.co/Ekam/Libra-TTS">Libra-TTS</a> · <a href="https://arxiv.org/html/2612.26159v1">LIVoice technical report</a>. Licenses: Tiny-Voca Apache-2.0; sanoTTS core MIT/Piper-dependent packs GPL and checkpoint-specific licensing; Libra source Apache-2.0, check published model and teacher terms; Phonon40 CC BY-NC 4.0. Research-only tests, no commercial deployment.</p>'
body+='<h2>Every exact input and model readback</h2><p>Download/extract the audio archives next to this report; files are raw generated WAV. The browser may restrict local audio playback, but CSV and all WAVs are included separately.</p>'
for r in RR:
 body+=f'<details><summary>{e(r["label"])} · {e(r["case"])} · {fmt(r["duration_s"])}s / {fmt(r["tts_s"])}s · error {fmt(r["error_pct"])}%</summary><p><b>Voice:</b> {e(r["voices"])} | <b>ASR:</b> {fmt(r["asr"])} | <b>ASR seconds:</b> {fmt(r["asr_s"])}</p><p><a href="wav/{e(r["wav_file"])}">Raw WAV file</a></p><p><b>Input text</b></p><pre>{e(r["reference"])}</pre><p><b>Readback (unaltered ASR output)</b></p><pre>{e(r["readback"])}</pre><small>SHA256 {e(r["sha256"])}</small></details>'
body+='<h2>Observed rejected calls and remedies</h2><div class=panel>'+table(['Model','Case/stage','Error'],[[r.get('model','ASR'),r.get('id',r.get('stage','')),r.get('error','')] for r in errors])+'</div><p>sano heart raw long text hit 207 phonemes; sentence segmentation and recursive word-boundary splits permitted generation. The PyPI registry lagged current Bengali/Mandarin aliases, so the official voice directories were downloaded by revision. Mandarin first failed because Piper’s external G2P dependency was absent; the model package contains a documented local dictionary-based Chinese G2P and public phoneme-input API, used for the successful retry. Its output is scored separately. The 26k English voice is one voice, not a real two-voice dialogue. The separate Libra ONNX run was stopped by an external-telemetry safety check after load, before audio was generated. We did not run it again. The publisher has an independent native PyTorch eager backend, which explicitly selects CPU without CUDA; model weights were downloaded separately and verified. Its benchmark did not import ONNX Runtime. Native PyTorch first stalled on FP16 codec operations. Exact FP16 values were promoted to FP32 and twelve [K,I,O] convolution kernels permuted to [O,K,I] for the publisher’s FP32 branch. The first promotion without layout conversion caused shape mismatch, corrected in the final successful run. This is a CPU adaptation, not unmodified stock inference or publisher ONNX performance. Model and codec files remain unchanged. No 0.6B model was substituted; no hosted service used.</p>'
body+='<h2>Reproducibility</h2><p>CPU: AMD EPYC 9V74, 9 visible threads, 9.7 GiB RAM, no GPU. Model loads, raw per-case inference seconds, exact prompts, output hashes, publisher model metadata and logs in reproducibility ZIP; generated WAVs in per-model archives. Model files not redistributed. All inference used downloaded local models; no paid API or external audio submission.</p></main></html>'
(F/'compact-tts-report.html').write_text(head+body,encoding='utf-8');assert len(RR)==len(rows)
# Save original model audio by family, split archives at 18 MB uncompressed to keep attachments reliable.
for m in models:
 fs=[W/r['wav_file'] for r in RR if r['model']==m]; batches=[];curr=[];n=0
 for p in fs:
  if curr and n+p.stat().st_size>18_000_000:batches.append(curr);curr=[];n=0
  curr.append(p);n+=p.stat().st_size
 if curr:batches.append(curr)
 for i,b in enumerate(batches,1):
  z=F/f'{m}-audio-{i}.zip'
  with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as f:
   for p in b:f.write(p,'wav/'+p.name)
  with zipfile.ZipFile(z) as f:assert f.testzip() is None
# Evidence without audio or model bytes.
with zipfile.ZipFile(F/'compact-tts-reproduce.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in sorted(D.iterdir()):
  if p.is_file():z.write(p,p.name)
 z.write(F/'summary.json','summary.json');z.write(F/'compact-tts-results.csv','compact-tts-results.csv')
with zipfile.ZipFile(F/'compact-tts-reproduce.zip') as z:assert z.testzip() is None
for r in RR:
 if r['case']=='10-long-horror-explainer':
  # Native pacing exact raw WAV in zip; MP3 listening excerpt at original speed.
  p=F/f'{r["model"]}-long-story.mp3'
  if p.exists():continue
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(W/r['wav_file']),'-codec:a','libmp3lame','-b:a','64k',str(p)],check=True)
for p in F.iterdir():print(p.name,p.stat().st_size)
