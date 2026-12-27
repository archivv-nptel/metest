import run_lesson as run,soundfile as sf,json
run.L=run.D/'application-turns.jsonl';run.load()
out=run.D/'application-readback.jsonl'
old={r['id'] for r in map(json.loads,out.read_text().splitlines())} if out.exists() else set()
for id,r in run.prev().items():
 if r.get('target')!='spa' or id in old:continue
 a,sr=sf.read(run.O/r['audio'],dtype='float32');hyp,sec=run.asr(a,sr,'es')
 x=dict(id=id,intermediate=r['translation_text'],nano_readback=hyp,seconds=sec)
 with out.open('a') as f:f.write(json.dumps(x,ensure_ascii=False)+'\n')
 print(json.dumps(x,ensure_ascii=False),flush=True)
