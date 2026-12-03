import numpy as np

def global_avg_pool(x: list) -> np.ndarray:
    """
    Returns a spatially averaged NumPy array with shape (C,) or (N, C).
    """
    # Write code here
    x = np.array(x)
    c = x.shape[0]
    h = x.shape[-2]
    w = x.shape[-1]
    gap = 1/(h*w)*np.sum(np.sum(x , axis=-2) , axis=-1)
    return gap
    pass