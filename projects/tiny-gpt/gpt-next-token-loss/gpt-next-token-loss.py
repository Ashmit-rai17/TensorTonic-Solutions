import torch


def next_token_loss(logits: torch.Tensor, targets: torch.Tensor) -> float:
    """
    Returns the mean cross-entropy over every position whose target is not -1.
    """
    filter = []
    for i in range(logits.shape[0]):
        for j in range(logits.shape[1]):
            if targets[i][j] != -1:
                filter.append(-torch.log_softmax(logits[i][j] , dim=-1)[targets[i][j]])
    filter = torch.Tensor(filter)
    loss = float(torch.mean(filter))
    return loss 
    pass
