# Reuse source PCM (not new synthetic speech) and split at the midpoint of
# verified forced-alignment pauses. Test only the four observed omission chunks.
import pathlib,json,numpy as np,soundfile as sf,hashlib
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
rows=json.loads((E/'alignments.json').read_text());source=json.loads((E/'source.json').read_text())
# Desired sentence boundaries, zero-based sentence ends in each source chunk.
boundaries={3:[0],4:[0,2],6:[1],7:[1]}
splits=[]
for r in rows:
 idx=r['chunk'];a,sr=sf.read(E/f'en-{idx:02d}.wav',dtype='float32');words=r['alignment']['chunks']
 assert not r['alignment']['unaligned_words'] and not r['alignment']['alignment_error']
 assert ' '.join(w['text'] for w in words)==r['reference']
 ends=[i for i,w in enumerate(words) if w['text'].endswith('.')]
 cut_indices=[ends[i] for i in boundaries[idx]];cuts=[0]
 for i in cut_indices:
  edge=(words[i]['timestamp'][1]+words[i+1]['timestamp'][0])/2;cuts.append(round(edge*sr))
 cuts.append(len(a));wi=[0]+[i+1 for i in cut_indices]+[len(words)]
 assert cuts==sorted(cuts)
 for j in range(len(cuts)-1):
  part=a[cuts[j]:cuts[j+1]];p=E/f'en-{idx:02d}-part{j+1}.wav';sf.write(p,part,sr,subtype='PCM_16')
  ref=' '.join(x['text'] for x in words[wi[j]:wi[j+1]])
  splits.append(dict(chunk=f'{idx}-{j+1}',parent=idx,reference=ref,audio=p.name,source_seconds=len(part)/sr,start_samples=cuts[j],end_samples=cuts[j+1],sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 assert sum(cuts[i+1]-cuts[i] for i in range(len(cuts)-1))==len(a)
(E/'repair-splits.json').write_text(json.dumps(splits,ensure_ascii=False,indent=2))
print('SPLITS',json.dumps(splits,ensure_ascii=False),flush=True)
# Import loads the same official local model. The wrapper generation function is shared.
from translate import infer,pack_audio
for r in splits:
 a,sr=sf.read(E/r['audio'],dtype='float32');infer('s2st-repair','ben',r['chunk'],pack_audio(a,sr),r['reference'],r['audio'])
