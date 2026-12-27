from pathlib import Path
exec(Path('download.py').read_text().split('with concurrent.futures.ThreadPoolExecutor')[0])
acquire(('hf-audio/omniasr-ctc-300m-v2','omni-ctc-300m',['config.json','model.safetensors','processor_config.json','tokenizer.json','tokenizer_config.json','vocab.json','generation_config.json']))
