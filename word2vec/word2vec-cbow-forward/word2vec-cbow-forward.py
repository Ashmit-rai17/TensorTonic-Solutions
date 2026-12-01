import torch
import torch.nn.functional as F

def cbow_forward(context_ids: torch.Tensor, target_id: int,
                 W_in: torch.Tensor, W_out: torch.Tensor) -> torch.Tensor:
    """
    Returns the scalar float64 CBOW cross-entropy loss.
    """
    m = len(context_ids)
    h = W_in[context_ids].mean(dim = 0)
    z = W_out@h
    logits = -F.log_softmax(z, dim = -1 )
    return logits[target_id]
    pass