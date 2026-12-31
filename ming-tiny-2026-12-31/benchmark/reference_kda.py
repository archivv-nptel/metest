
import torch
from fla.modules.l2norm import l2norm_fwd
from fla.ops.kda.naive import naive_recurrent_kda,naive_chunk_kda
from fla.ops.kda.gate import naive_kda_gate,naive_kda_lowerbound_gate

def prepare(q,k,g,A_log,dt_bias,normalize,gate,lower_bound):
 if normalize: q=l2norm_fwd(q.contiguous())[0]; k=l2norm_fwd(k.contiguous())[0]
 if gate: g=naive_kda_gate(g,A_log,dt_bias) if lower_bound is None else naive_kda_lowerbound_gate(g,A_log,dt_bias,lower_bound=lower_bound)
 return q,k,g

def reference_kda(q,k,v,g,beta,scale=None,initial_state=None,output_final_state=False,use_qk_l2norm_in_kernel=False,use_gate_in_kernel=False,cu_seqlens=None,safe_gate=False,lower_bound=None,A_log=None,dt_bias=None,**kwargs):
 assert cu_seqlens is None and not kwargs, 'Only publisher fixed-length inference contract supported'
 with torch.autocast('cuda',enabled=False):
  q,k,g=prepare(q,k,g,A_log,dt_bias,use_qk_l2norm_in_kernel,use_gate_in_kernel,lower_bound)
  y,state=naive_recurrent_kda(q,k,v,g,beta,scale=scale,initial_state=initial_state,output_final_state=output_final_state)
  return y.to(q.dtype),state
