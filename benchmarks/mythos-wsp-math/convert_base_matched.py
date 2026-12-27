"""Convert exact pinned Qwen base to BF16 GGUF; disable optional fusing/MTP to align publisher GGUF layout."""
import sys,pathlib,runpy
D=pathlib.Path(__file__).resolve().parent;S=D/'llama-src';sys.path.insert(0,str(S));sys.path.insert(0,str(S/'gguf-py'))
from conversion.qwen import Qwen3_5TextModel
Qwen3_5TextModel._SHARED_INPUT_MERGES=()
sys.argv=[str(S/'convert_hf_to_gguf.py'),str(D/'base'),'--outtype','bf16','--no-nextn','--outfile',str(D/'Qwen3.5-0.8B-matched-base-bf16.gguf')]
runpy.run_path(str(S/'convert_hf_to_gguf.py'),run_name='__main__')
