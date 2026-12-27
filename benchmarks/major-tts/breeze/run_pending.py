import pathlib,json,subprocess,sys,os,re,wave,hashlib,time
D=pathlib.Path(__file__).resolve().parent;W=D.parent;T=pathlib.Path('/tmp/major-tts');M=sys.argv[1]
models={'omni':('omnivoice',W/'major-tts-models/omnivoice-q8_0.gguf'),'ming':('ming3_tts',W/'major-tts-models/ming-3.0-tts-0.5b-q8_0.gguf'),'qwen06':('qwen3_tts',W/'major-tts-models/qwen3-tts-12hz-0.6b-base-q8_0.gguf'),'qwen17':('qwen3_tts',W/'major-tts-models/qwen3-tts-12hz-1.7b-base-q8_0_v2.gguf')};family,model=models[M];o=D/M;o.mkdir(exist_ok=True);log=o/'cli.log';req=json.loads((D/(M+'-requests.json')).read_text())['requests'];done=set()
for f in o.glob('*.wav'):
 try:
  with wave.open(str(f)) as a:assert a.getnframes()>0;done.add(f.stem)
 except Exception:pass
# Preserve every complete waveform. Validate missing timing from actual log traces separately; never re-run blindly.
left=[r for r in req if r['id'] not in done];print(M,'completed',len(done),'remaining',len(left),flush=True)
if not left:quit()
# One model at a time. If user prioritizes long-form, start full long story first.
if '--long-first' in sys.argv:left.sort(key=lambda r:0 if r['id']=='10-long-horror-explainer' else 1)
# If time or restart is a concern, caller can specify a set/cap of whole requests, but must later finish all remaining requests.
for a in sys.argv[2:]:
 if a.startswith('--ids='):
  ids=a.split('=',1)[1].split(',');left=[r for r in left if r['id'] in ids]
 if a.startswith('--limit='):left=left[:int(a.split('=')[1])]
if not left:quit()
p=D/(M+'-pending.json');p.write_text(json.dumps({'requests':left},ensure_ascii=False,indent=2));R=T/'runtime-portable';assert model.is_file() and (R/'audiocpp_cli').is_file()
cmd=[str(R/'audiocpp_cli'),'--family',family,'--task','tts','--model',str(model),'--backend','cpu','--mode','offline','--threads','6','--metrics','--log','--load-progress','0','--request-sequence',str(p),'--out-dir',str(o)]
with log.open('a') as f:
 f.write('\n# Resuming pending whole requests '+str([x['id'] for x in left])+'\n');f.flush();r=subprocess.run(cmd,cwd=R,stdout=f,stderr=subprocess.STDOUT)
print('Exit',r.returncode);sys.exit(r.returncode)
