def count_parameters(vocab_size: int, block_size: int, n_layer: int, n_embd: int, tie_weights: bool) -> dict:
    """
    Returns the number of learned numbers in each part of a GPT-2 style model, plus the total.
    """
    token_embd = vocab_size*n_embd
    position_embd = block_size*n_embd
    d = n_embd
    attention = ((3*d*d + 3*d) + (d*d + d))*n_layer
    mlp = ((d*4*d + 4*d) + (4*d*d + d))*n_layer
    layer_norm = 2*2*d*n_layer + 2*d
    lm_head = 0
    if tie_weights == False:
        lm_head = token_embd
    total = token_embd + position_embd + attention + mlp + layer_norm + lm_head
    return {"token_embedding": token_embd, "position_embedding": position_embd, "attention": attention, "mlp": mlp, "layer_norm": layer_norm, "lm_head": lm_head, "total": total}
    pass
    
