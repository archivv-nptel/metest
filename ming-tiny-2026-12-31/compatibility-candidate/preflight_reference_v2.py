"""T4 preflight: isolate FLA normalization/device-context failures without model weights."""
import json, pathlib, sys, torch
from fla.modules.l2norm import l2norm_fwd
from fla.ops.kda.naive import naive_recurrent_kda
from fla.ops.kda.gate import naive_kda_lowerbound_gate
OUT=pathlib.Path('/kaggle/working/ming_tiny_benchmark')

def norm_torch(x):
    f=x.float()
    return (f*torch.rsqrt(f.square().sum(-1,keepdim=True)+1e-6)).to(x.dtype)

def stats(x):
    finite=torch.isfinite(x)
    a=x[finite].float().abs()
    return {'finite':bool(finite.all()),'nan':int(x.isnan().sum()),'inf':int(x.isinf().sum()),'maxabs':float(a.max()) if a.numel() else None}

assert torch.cuda.device_count()==2
rows=[]
# Match failed prefill dimensions as well as previously checked lengths.
for gpu in range(2):
  dev=torch.device(f'cuda:{gpu}')
  for t in [1,32,64,118,119,120,142,150]:
    gen=torch.Generator(device=dev).manual_seed(6420+t)
    shape=(1,t,16,128)
    with torch.cuda.device(dev):
      q,k,v,g=[torch.randn(shape,generator=gen,device=dev,dtype=torch.float32).to(torch.bfloat16) for _ in range(4)]
      beta=torch.rand(shape[:-1],generator=gen,device=dev)
      A=torch.randn((16,),generator=gen,device=dev)
      bias=torch.randn((16*128,),generator=gen,device=dev)*0.1
      state=torch.randn((1,16,128,128),generator=gen,device=dev)*0.01
      gt=naive_kda_lowerbound_gate(g,A,bias,lower_bound=-5.)
      qt,kt=norm_torch(q),norm_torch(k)
      y0,s0=naive_recurrent_kda(qt,kt,v,gt,beta,initial_state=state,output_final_state=True)
      assert torch.isfinite(y0).all() and torch.isfinite(s0).all()
    row={'device':str(dev),'T':t,'torch_q':stats(qt),'torch_k':stats(kt),'torch_y':stats(y0),'torch_state':stats(s0)}
    # Same physical card, explicit context; never launch cross-device test against a live model.
    try:
      with torch.cuda.device(dev):
        qn=l2norm_fwd(q.contiguous())[0];kn=l2norm_fwd(k.contiguous())[0]
        yn,sn=naive_recurrent_kda(qn,kn,v,gt,beta,initial_state=state,output_final_state=True)
      row['native_q']=stats(qn);row['native_k']=stats(kn);row['native_y']=stats(yn);row['native_state']=stats(sn)
      row['max_q_abs_error']=float((qn.float()-qt.float()).abs().max())
      row['max_k_abs_error']=float((kn.float()-kt.float()).abs().max())
      row['max_output_abs_error']=float((yn.float()-y0.float()).abs().max())
      row['max_state_abs_error']=float((sn-s0).abs().max())
      row['parity']=bool(torch.allclose(qn.float(),qt.float(),atol=0.002,rtol=0.01) and torch.allclose(kn.float(),kt.float(),atol=0.002,rtol=0.01) and torch.allclose(yn.float(),y0.float(),atol=0.002,rtol=0.015625) and torch.allclose(sn,s0,atol=2e-5,rtol=2e-4))
    except Exception as e:
      row['native_error']=type(e).__name__+': '+str(e)[:500]
      row['parity']=False
    rows.append(row);print('L2NORM_DEVICE_PREFLIGHT',json.dumps(row),flush=True)
    (OUT/'reference-v2-preflight.json').write_text(json.dumps(rows,indent=2))
print('REFERENCE_V2_PREFLIGHT_FINISHED',sum(x.get('parity',False) for x in rows),'of',len(rows),flush=True)
