import torch
import torch.nn.functional as F

def sgns_loss(center_vec: torch.Tensor, pos_vec: torch.Tensor,
              neg_vecs: torch.Tensor) -> torch.Tensor:
    """
    Returns the scalar float64 SGNS loss.
    """
    pos_loss = torch.log(torch.sigmoid(pos_vec@center_vec))
    neg_loss = torch.sum(torch.log(torch.sigmoid(-neg_vecs@center_vec)))
    return -pos_loss - neg_loss
    pass