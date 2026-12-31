"""Candidate T4 compatibility backend, to be used only after preflight parity."""
import torch
from fla.ops.kda.naive import naive_recurrent_kda
from fla.ops.kda.gate import naive_kda_gate,naive_kda_lowerbound_gate

def finite(x,name):
    if x is not None and not torch.isfinite(x).all():
        raise FloatingPointError(f'FIRST_NONFINITE V2 {name} {x.device} {x.dtype} {tuple(x.shape)} nan {int(x.isnan().sum())} inf {int(x.isinf().sum())}')
    return x

def norm_torch(x):
    # Same official v0.4.2 l2norm_fwd equation, epsilon and original dtype.
    f=x.float()
    return (f*torch.rsqrt(f.square().sum(-1,keepdim=True)+1e-6)).to(x.dtype)

def reference_kda(q,k,v,g,beta,scale=None,initial_state=None,output_final_state=False,use_qk_l2norm_in_kernel=False,use_gate_in_kernel=False,cu_seqlens=None,safe_gate=False,lower_bound=None,A_log=None,dt_bias=None,**kwargs):
    assert cu_seqlens is None and not kwargs, 'Only publisher fixed-length inference contract supported'
    assert q.device==k.device==v.device==g.device==beta.device
    with torch.cuda.device(q.device), torch.autocast('cuda',enabled=False):
        if use_qk_l2norm_in_kernel:
            q=finite(norm_torch(q),'normalized q');k=finite(norm_torch(k),'normalized k')
        if use_gate_in_kernel:
            g=naive_kda_gate(g,A_log,dt_bias) if lower_bound is None else naive_kda_lowerbound_gate(g,A_log,dt_bias,lower_bound=lower_bound)
            finite(g,'gate')
        y,state=naive_recurrent_kda(q,k,v,g,beta,scale=scale,initial_state=initial_state,output_final_state=output_final_state)
        return finite(y.to(q.dtype),'recurrent output'),finite(state,'recurrent state')
