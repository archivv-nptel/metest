"""Verify the repository's preserved evidence hashes and Markdown index links."""
import csv,hashlib,re,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((R/'index/files.csv').open()));bad=[]
for r in rows:
 p=R/r['path']
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']: bad.append(r['path'])
for p in [R/x for x in ['README.md','MASTER_REPORT.md','AUDIO_INDEX.md','CASE_INDEX.md','SOURCE_ARCHIVES.md']]+list((R/'cases').rglob('*.md')):
 for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  url=urllib.parse.unquote(url)
  if not url.startswith(('https://','http://','#')) and not (p.parent/url).exists():bad.append(f'{p.relative_to(R)}: {url}')
assert not bad,bad
print(f'Verified {len(rows)} evidence file hashes and generated Markdown links.')
