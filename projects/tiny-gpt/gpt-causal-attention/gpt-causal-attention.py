import math
import torch


def causal_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> tuple:
    """
    Returns (output, weights) where each position attends only to itself and earlier positions.
    """
    s = torch.Tensor
    s = q@k.transpose(-2 , -1) / math.sqrt(q.shape[-1])
    T = q.shape[-2]
    mask = torch.ones(T , T , dtype = torch.bool).tril()
    out = torch.softmax(s.masked_fill(~mask , float('-inf')) , dim=-1)
    return (out@v , out)
    pass
