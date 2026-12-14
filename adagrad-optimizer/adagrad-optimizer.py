import numpy as np

def adagrad_step(w: list, g: list, G: list, lr: float = 0.01, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with new_w and new_G.
    """
    # Write code here
    w = np.array(w)
    G = np.array(G)
    g = np.array(g)
    Gt = G + g**2
    wt =  w - lr*(g/(np.sqrt(Gt + eps)))
    return  {"new_w": wt, "new_G": Gt}
    pass