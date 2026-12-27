"""Download only the verified public publisher files; run explicitly before launch."""
import hashlib,json,tarfile,subprocess,urllib.request
from pathlib import Path
A=Path(__file__).resolve().parent;V=A.parent;manifest=json.loads((A/'model-manifest.json').read_text())
m=manifest['mythos_original'];q=manifest['mythos_q4'];rt=manifest['llama_cpp']
models=V/'models/mythos-wsp';models.mkdir(parents=True,exist_ok=True);runtime=V/'runtime';runtime.mkdir(exist_ok=True)
def digest(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def download(url,p,sha):
 if p.exists():
  if digest(p)!=sha:raise ValueError(f'Existing file checksum mismatch: {p.name}')
  return
 tmp=p.with_suffix(p.suffix+'.part')
 with urllib.request.urlopen(url,timeout=120) as r, tmp.open('wb') as f:
  while b:=r.read(4*1024*1024):f.write(b)
 if digest(tmp)!=sha:raise ValueError('Downloaded checksum mismatch')
 tmp.rename(p)
bf=models/'Mythos-WSP-Qwen3.5-0.8B-bf16.gguf'
download(f'https://huggingface.co/{m["repo"]}/resolve/{m["revision"]}/{bf.name}',bf,m['sha256'])
assert bf.stat().st_size==m['size']
archive=V/rt['asset']
download(f'https://github.com/ggml-org/llama.cpp/releases/download/{rt["tag"]}/{rt["asset"]}',archive,rt['sha256'])
with tarfile.open(archive) as t:t.extractall(runtime,filter='data')
out=models/'Mythos-WSP-Qwen3.5-0.8B-Q4_K_M.gguf'
if not out.exists():subprocess.run([str(runtime/'llama-b13712/llama-quantize'),str(bf),str(out),'Q4_K_M','6'],check=True)
print('Quantized SHA256:',digest(out),'bytes:',out.stat().st_size)
if digest(out)!=q['sha256']:raise ValueError('Quantized bytes differ from the tested artifact; investigate before benchmark comparisons')
print('All verified')
