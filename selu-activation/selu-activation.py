import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    x = np.array(x)
    lamb = 1.0507
    alpha = 1.6733
    selux = np.where(x > 0 , lamb*x , lamb*alpha*(np.exp(x)-1))
    return selux
    pass