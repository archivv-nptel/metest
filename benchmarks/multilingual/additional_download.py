from pathlib import Path
code=Path('download.py').read_text().split('with concurrent.futures.ThreadPoolExecutor')[0];exec(code)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(acquire,[('facebook/mms-tts-spa','mms-spa',models[0][2]),('facebook/mms-tts-fra','mms-fra',models[0][2])]))
