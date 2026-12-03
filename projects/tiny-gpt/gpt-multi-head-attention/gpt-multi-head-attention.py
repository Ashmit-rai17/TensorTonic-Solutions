import math
import torch


def multi_head_causal_attention(x: torch.Tensor, w_qkv: torch.Tensor, b_qkv: torch.Tensor,
                                w_proj: torch.Tensor, b_proj: torch.Tensor, heads: int) -> torch.Tensor:
    """
    Returns a (B, T, D) tensor: causal self-attention with several heads, merged and projected.
    """
    qkv = x@w_qkv + b_qkv
    B = x.shape[0]
    T = x.shape[1]
    D = x.shape[-1]
    q , k , v = qkv.split(D , dim=-1)
    h = D // heads
    q = q.reshape(B , T , heads , h)
    q = q.transpose(1 , 2)
    k = k.reshape(B , T , heads  , h)
    k = k.transpose(1 , 2)
    k = k.transpose(-2 , -1)
    v = v.reshape(B , T , heads ,  h)
    v = v.transpose(1 , 2)
    mask = torch.ones(T , T , dtype = torch.bool).tril()
    s = q@k/math.sqrt(h)
    out = torch.softmax(s.masked_fill(~mask , float('-inf')), dim=-1)
    out = out@v
    out = out.transpose(1 , 2)
    out = out.reshape(B , T , D)
    return out@w_proj + b_proj
    pass
