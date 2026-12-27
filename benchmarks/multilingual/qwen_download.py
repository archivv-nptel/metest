from pathlib import Path
exec(Path('download.py').read_text().split('with concurrent.futures.ThreadPoolExecutor')[0])
acquire(('unsloth/Qwen3.5-0.8B-GGUF','qwen-0.8b',['Qwen3.5-0.8B-Q4_K_M.gguf']))
