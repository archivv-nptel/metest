import pathlib,json,hashlib,numpy as np,soundfile as sf
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
rs=[r for r in map(json.loads,(E/'translation.jsonl').read_text().splitlines()) if r.get('status')=='ok']
raw={r['chunk']:r for r in rs if r['kind']=='s2st' and r['lang']=='ben'}
repair={r['chunk']:r for r in rs if r['kind']=='s2st-repair' and r['lang']=='ben'}
split_files=['repair-splits.json','repair-final-splits.json','repair-chunk1-splits.json','repair-chunk1-final-splits.json']
smeta={r['chunk']:r for fn in split_files if (E/fn).exists() for r in json.loads((E/fn).read_text())}
# Original slices: choose only one rendering per consecutive source span; diagnostics
# such as initial 7-2 are retained in evidence but not placed in the repaired WAV.
sel={1:['1-1','1-2a','1-2b'],3:['3-1','3-2'],4:['4-1','4-2','4-3'],6:['6-1','6-2'],7:['7-1','7-2a','7-2b']}
chosen=[];source_audits=[]
for i in range(1,9):
 if i in sel and all(k in repair for k in sel[i]):
  full,sr=sf.read(E/f'en-{i:02d}.wav',dtype='int16');xs=[]
  for k in sel[i]:
   md=smeta[k];a,sr2=sf.read(E/md['audio'],dtype='int16');assert sr==sr2;assert np.array_equal(a,full[md['start_samples']:md['end_samples']]);xs.append(a)
  assert np.array_equal(np.concatenate(xs),full);source_audits.append(dict(chunk=i,exact_pcm_reconstruction=True,selected=sel[i]))
  chosen.extend(repair[k] for k in sel[i])
 else:chosen.append(raw[i]);source_audits.append(dict(chunk=i,exact_pcm_reconstruction=True,selected=[i]))
parts=[]
for i,r in enumerate(chosen):
 a,sr=sf.read(E/r['audio'],dtype='int16');assert sr==16000;parts.append(a)
 if i<len(chosen)-1:parts.append(np.zeros(3200,dtype=np.int16))
a=np.concatenate(parts);fname='english-to-ben-resegmented.wav';sf.write(E/fname,a,16000,subtype='PCM_16')
summary=dict(type='repair-combined',lang='ben',source_seconds=120,audio_seconds=len(a)/16000,selected_inference_seconds=sum(r['inference_seconds'] for r in chosen),all_repair_inference_seconds=sum(r['inference_seconds'] for r in repair.values()),original_inference_seconds=sum(r['inference_seconds'] for r in raw.values()),filename=fname,selected=[dict(kind=r['kind'],chunk=r['chunk'],audio=r['audio'],translation_text=r['translation_text']) for r in chosen],source_audits=source_audits,sha256=hashlib.sha256((E/fname).read_bytes()).hexdigest())
(E/'repaired-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in summary.items() if k not in ('selected','source_audits')},ensure_ascii=False))
