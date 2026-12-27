import pathlib,json,numpy as np,soundfile as sf,hashlib
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
r=next(r for r in json.loads((E/'alignments.json').read_text()) if r['chunk']==7)
words=r['alignment']['chunks'];idx=next(i for i,w in enumerate(words) if w['text']=='conditions.')
edge=round((words[idx]['timestamp'][1]+words[idx+1]['timestamp'][0])*8000)
old=next(x for x in json.loads((E/'repair-splits.json').read_text()) if x['chunk']=='7-2')
a,sr=sf.read(E/'en-07.wav',dtype='float32')
counts=[old['start_samples'],edge,old['end_samples']];assert counts==sorted(counts)
splits=[]
for j,(lo,hi) in enumerate(zip(counts,counts[1:])):
 ident='7-2'+('a' if j==0 else 'b');fn=f'en-{ident}.wav'
 sf.write(E/fn,a[lo:hi],sr,subtype='PCM_16');ref='That reading was physically impossible under the stated conditions.' if j==0 else 'The obvious conclusion was to check whether the instrument had failed.'
 splits.append(dict(chunk=ident,parent=7,reference=ref,audio=fn,source_seconds=(hi-lo)/sr,start_samples=lo,end_samples=hi,sha256=hashlib.sha256((E/fn).read_bytes()).hexdigest()))
(E/'repair-final-splits.json').write_text(json.dumps(splits,ensure_ascii=False,indent=2))
from translate import infer,pack_audio
for r in splits:
 a,sr=sf.read(E/r['audio'],dtype='float32');infer('s2st-repair','ben',r['chunk'],pack_audio(a,sr),r['reference'],r['audio'])
