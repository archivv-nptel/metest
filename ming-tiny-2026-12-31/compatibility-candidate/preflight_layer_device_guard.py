import os,sys,pathlib,json,time,torch
os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_DATASETS_OFFLINE='1',BAILING_KDA_FUSED_RECURRENT='0')
SRC=pathlib.Path('/kaggle/working/ming-tiny-source');ROOT=pathlib.Path('/kaggle/working/ming_tiny_weights');OUT=pathlib.Path('/kaggle/working/ming_tiny_benchmark')
sys.path[:0]=[str(SRC),str(OUT)]
from ming_tiny.configuration_lingv3_tts import LingV3TTSConfig
import ming_tiny.modeling_bailing_moe_v3 as bm
from ming_tiny.modeling_bailing_moe_v3 import BailingMoeV3KimiDeltaAttention
from transformers.cache_utils import DynamicCache
from reference_kda_device_guard import reference_kda
bm.chunk_kda=reference_kda
config=LingV3TTSConfig.from_pretrained(str(ROOT),local_files_only=True)
assert torch.cuda.device_count()==2
rows=[]
for i in range(2):
    with torch.cuda.device(i),torch.inference_mode():
        layer=BailingMoeV3KimiDeltaAttention(config.llm_config,layer_idx=0).to(device=f'cuda:{i}',dtype=torch.bfloat16).eval()
        layer.A_log.data=layer.A_log.float().data; layer.dt_bias.data=torch.zeros_like(layer.dt_bias,dtype=torch.float32)
        torch.manual_seed(100+i)
        for n,p in layer.named_parameters():
            if n not in ('A_log','dt_bias'):p.normal_(0,0.01)
        for t in (118,120,150):
            x=torch.randn((1,t,config.llm_config.hidden_size),device=f'cuda:{i}',dtype=torch.bfloat16)*0.02
            cache=DynamicCache();start=time.monotonic()
            with torch.autocast('cuda',dtype=torch.bfloat16):
                y=layer(x,past_key_value=cache)[0]
                yd=layer(x[:,:1],past_key_value=cache)[0]
            torch.cuda.synchronize(i)
            passed=y.shape==x.shape and yd.shape==x[:,:1].shape and torch.isfinite(y).all() and torch.isfinite(yd).all()
            row={'gpu':i,'prefill':t,'prefill_shape':list(y.shape),'decode_shape':list(yd.shape),'finite':bool(passed),'seconds':time.monotonic()-start}
            rows.append(row);print('PUBLISHER_LAYER_DEVICE_GUARD',json.dumps(row),flush=True)
            assert passed
        del layer,x,y,yd,cache
        torch.cuda.empty_cache()
(OUT/'publisher-layer-device-guard.json').write_text(json.dumps(rows,indent=2))
print('PUBLISHER_LAYER_DEVICE_GUARD_PASS',len(rows),'of 6',flush=True)
