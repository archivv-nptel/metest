import pathlib,json,soundfile as sf,hashlib
D=pathlib.Path(__file__).resolve().parent;E=D/'evidence'
r=json.loads((E/'alignment-chunk1.json').read_text())[0];words=r['alignment']['chunks'];idx=next(i for i,w in enumerate(words) if w['text']=='years.')
old=next(x for x in json.loads((E/'repair-chunk1-splits.json').read_text()) if x['chunk']=='1-2')
a,sr=sf.read(E/'en-01.wav',dtype='float32');edge=round((words[idx]['timestamp'][1]+words[idx+1]['timestamp'][0])*8000)
out=[]
for j,(lo,hi) in enumerate([(old['start_samples'],edge),(edge,old['end_samples'])]):
 ident='1-2'+('a' if j==0 else 'b');fn=f'en-{ident}.wav';sf.write(E/fn,a[lo:hi],sr,subtype='PCM_16')
 ref='The observatory had been abandoned for nearly forty years.' if j==0 else 'The receiver was disconnected, and the nearest road had collapsed in the winter flood.'
 out.append(dict(chunk=ident,parent=1,reference=ref,audio=fn,source_seconds=(hi-lo)/sr,start_samples=lo,end_samples=hi,sha256=hashlib.sha256((E/fn).read_bytes()).hexdigest()))
(E/'repair-chunk1-final-splits.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
from translate import infer,pack_audio
for r in out:
 a,sr=sf.read(E/r['audio'],dtype='float32');infer('s2st-repair','ben',r['chunk'],pack_audio(a,sr),r['reference'],r['audio'])
