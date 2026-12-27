import csv,html,json,statistics, pathlib,shutil,zipfile
from datetime import datetime
D=pathlib.Path('.');E=D/'evidence'
def rows(p):
 return [x for x in map(json.loads,p.read_text().splitlines()) if 'wer' in x]
def esc(x):return html.escape(str(x))
def fmt(v):return 'N/A' if v is None else f'{v:.2f}' if isinstance(v,float) else str(v)
def tbl(headers,data):
 return '<table><thead><tr>'+''.join(f'<th>{esc(x)}</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{esc(fmt(x))}</td>' for x in r)+'</tr>' for r in data)+'</tbody></table>'
profiles={}
for p in ['overlap','balanced','optimized']:
 f=E/p/'results.json'
 if f.exists():profiles[p]=json.loads(f.read_text())
assert profiles and all(len(r)==5 for r in profiles.values())
def score(rows):
 if sum(m['status']=='ok' for m in rows)!=4 or sum(m['status']=='interrupted' for m in rows)!=1:return float('inf')
 return statistics.median(m['Voice_to_Voice_TTFA_ms'] for m in rows if m['Voice_to_Voice_TTFA_ms'] is not None)
valid={p:r for p,r in profiles.items() if score(r)!=float('inf')};assert valid, 'no completed five-turn profile';best=min(valid,key=lambda p:score(valid[p]));a=profiles[best]
for f in ['s2s-benchmark.csv','s2s-conversation-demo.wav']:shutil.copy2(E/best/f,D/f)
bf=rows(E/'bf16-isolated.jsonl');onnx=rows(E/'onnx-isolated.jsonl')
assert len(bf)==len(onnx)==6
phase=[]
for b,rr in [('BF16',bf),('Q4 ONNX',onnx)]:
 for s in [3,6,12]:
  x=[r for r in rr if r['duration_s']==s];phase.append([b,s,statistics.median(r['ms'] for r in x),max(r['peak_rss_mib'] for r in x),max(r['wer'] for r in x),x[-1]['hyp']])
metrics=['case','User_Audio_s','raw_input_s','STT_ms','LLM_TTFT_ms','TTS_First_Chunk_ms','Voice_to_Voice_TTFA_ms','Total_Turn_ms','Barge_In_Abort_ms','Peak_RSS_GiB','status']
idx=[r for r in a if r['case']==3][0]
llm=json.loads((E/'llm.jsonl').read_text().splitlines()[-1]);backend=(E/'selected-backend.txt').read_text().strip()
s=['<!doctype html><html><meta charset="utf-8"><title>S2S Benchmarks</title><style>body{font:16px system-ui;margin:32px auto;max-width:1180px;padding:0 25px;color:#172738}h1,h2{color:#163c59}table{border-collapse:collapse;width:100%;font-size:13px;overflow-wrap:anywhere}th,td{border:1px solid #bac9d5;text-align:left;padding:6px}th{background:#dce8f0}pre{white-space:pre-wrap;background:#f5f7fa;padding:12px}audio{width:100%}article{border:1px solid #ced9df;border-radius:10px;padding:16px;margin:16px 0}.note{background:#fff2d4;padding:12px}</style><h1>Local streaming speech-to-speech — measured report</h1>']
s.append(f'<p>Run date: {esc(datetime.now().isoformat())}. Selected STT: {esc(backend)}. Best measured overlapping profile: {esc(best)}. Audio and text are real outputs from the installed models, not fabricated.</p>')
s.append('<h2>Phase 0: hardware and hot-model audit</h2><pre>'+esc((E/'hardware.txt').read_text())+'</pre><h3>Hot TTS</h3><pre>'+esc((E/'tts-probe.log').read_text())+'</pre>')
s.append('<p>The exact named ONNX conversion has FP32, Q4 and Q4F16, not INT8/Q8. Q4 was tested as the available alternative. Initial trials overlapped compilation and are retained in evidence but excluded from isolated selection. Platform telemetry was explicitly disabled after the initial test was blocked; no external API inference used.</p>'+tbl(['ASR','input s','Median wall ms (2 repeats)','Peak RSS MiB','Worst WER','Exact output'],phase))
s.append('<p>Q4 chosen for median short-turn latency and lower peak memory; BF16 wins the 12-second fixture. All six runs per backend had zero normalized word error on these three easy samples. This is not a wide accuracy guarantee.</p>')
s.append('<h2>Phase 1: local LLM</h2><p>Official LiquidAI LFM3-1.7B Q4_K_M GGUF; non-thinking prompt branch explicitly sets an empty thinking block, streamed token IDs, 4 historical turns.</p>'+tbl(list(llm.keys()),[list(llm.values())]))
s.append('<h2>Phase 2/3: architecture and verification</h2><p>One hot instance each, in-memory audio, VAD onset/endpoint with pre-roll, overlapping clause and PCM queues, native CPU LLM abort plus TTS next-chunk cleanup, turn-tagged audio, bounded single-session WebSocket. UI has no front-end dependencies; browser JS syntax and mocked transport verified. No physical microphone or loudspeaker test; production exposure not verified.</p><pre>'+esc((E/'final-tests.log').read_text())+'</pre><pre>'+esc((E/'server-test.log').read_text())+'</pre>')
s.append('<h2>Phase 4: real headless benchmarking</h2><p>Five cases fed in real time at 16 kHz. Chronology: 1,2,3,5,4; case 5 interrupts case 3; case 4 follows up on case 2. Voice_to_Voice_TTFA_ms is measured from VAD-estimated last voiced sample to server first PCM emission, not physical speaker onset. User_Audio_s includes VAD-retained padding; raw_input_s is original WAV duration. RSS is process peak, not a per-turn incremental allocation. Total_Turn_ms is time to generation completion/abort, which may differ from playback duration.</p>')
for p,r in profiles.items():s.append(f'<h3>{esc(p)}</h3>'+tbl(metrics,[[m.get(k) for k in metrics] for m in r]))
s.append('<h3>Profile comparison</h3>'+tbl(['Profile','Median TTFA ms','Abort ms','Old packets after clear','Peak RSS GiB'],[[p,score(r),next(m['Barge_In_Abort_ms'] for m in r if m['case']==3),next(m.get('Old_packets_after_clear') for m in r if m['case']==3),max(m['Peak_RSS_GiB'] for m in r)] for p,r in profiles.items()]))
s.append('<p>Overlap: LLM 4/TTS 4, no pin. Balanced: LLM 3/TTS 2, disjoint affinity. Optimized (if present): LLM 4/TTS 3 with affinity, shorter first sentence prompt and native LLM CPU abort callback. All STT 6 threads. This is a profile comparison, not isolation of every variable. Different model response lengths can affect latency.</p>')
s.append(f'<p>Interrupted case: old engine abort {esc(fmt(idx.get("Barge_In_Abort_ms")))} ms (LLM {esc(fmt(idx.get("LLM_Abort_ms")))} ms, TTS {esc(fmt(idx.get("TTS_Abort_ms")))} ms); injection-to-clear {esc(fmt(idx.get("Interrupt_injection_to_clear_ms")))} ms; old packets emitted after clear {esc(idx.get("Old_packets_after_clear","N/A"))}; queued samples discarded {esc(idx.get("Discarded_buffered_samples","N/A"))}. Sub-300 ms threshold: {esc("PASS" if idx.get("Barge_In_Abort_ms") is not None and idx["Barge_In_Abort_ms"]<300 else "NOT VERIFIED / FAIL")}. 75% hardware RAM ceiling: {esc("PASS" if max(m["Peak_RSS_GiB"] for m in a)<.75*10451402752/2**30 else "FAIL")}.</p>')
s.append('<h2>Exact playable inputs and replies</h2><audio controls src="s2s-conversation-demo.wav"></audio>')
for m in a:
 i=m['case'];s.append(f'<article><h3>Case {i}</h3><strong>Reference:</strong> {esc(m["reference"])}<br><audio controls src="evidence/user-{i}.wav"></audio><p><strong>STT:</strong> {esc(m["transcript"])}</p><p><strong>LLM:</strong> {esc(m["reply"])}</p><p>Spoken chunks: {esc(m.get('spoken_chunks','not logged for this profile'))}</p><audio controls src="evidence/{best}/assistant-{i}.wav"></audio></article>')
if (E/'real-websocket.log').exists():
 s.append('<h2>Real-model ASGI/WebSocket transport</h2><pre>'+esc((E/'real-websocket.log').read_text())+'</pre>')
s.append('<h2>Limitations and next optimization</h2><p>All completed profiles recognized the exact numeric fields 0.003 mm and 99th. The selected optimized profile remembered the correct decimal and conversion. The unpinned profile also remembered the decimal but incorrectly paraphrased three thousandths as one thousandth of a millimeter; generated answers still require numeric verification. The optimized raw joke response contained an emoji despite the voice prompt; the measured original normalizer allowed it through. The final version strips emoji and brackets (unit-tested; the measured source is retained). Inspect exact case 2 transcript, decimal and ordinal, and case 4 memory answer; normalization can prevent a spoken output formatting mistake but cannot restore information lost by ASR. The larger or quantized backend is not automatically more accurate. End-to-end live microphone, echo rejection, deployment, load and long-duration tests remain outside these headless runs. The first-clause wait is a major component: the median remaining first-audio time after recorded STT, first token and first PCM is {RESIDUAL} ms (includes endpointing, scheduling and clause accumulation, not measured as one stage). A smaller faster local language model is the next candidate, benchmarked on the same conversation and precision constraints.</p>')
residual=statistics.median(m['Voice_to_Voice_TTFA_ms']-m['STT_ms']-m['LLM_TTFT_ms']-m['TTS_First_Chunk_ms'] for m in a)
s=[x.replace('{RESIDUAL}',f'{residual:.1f}') for x in s]
s.append('<p class="note">Phonon 40M is CC BY-NC 4.0; user indicated permission. Confirm independent rights for commercial use. The optional external API connector was not invoked. Reproduce via README.md.</p></html>')
(D/'s2s-report.html').write_text(''.join(s))
include=[*D.glob('*.py'),D/'README.md',D/'requirements.txt',D/'run_bench_when_ready.sh',D/'s2s-report.html',D/'s2s-benchmark.csv',D/'s2s-conversation-demo.wav',*list((D/'s2s_studio').glob('*.py')),*list((D/'static').glob('*')), *[p for p in E.rglob('*') if p.is_file()]]
with zipfile.ZipFile(D/'s2s-evidence.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in include:
  if p.is_file():z.write(p,str(p))
with zipfile.ZipFile(D/'s2s-evidence.zip') as z:assert z.testzip() is None
print('BEST',best,'rows',len(a),'files',len(include))
