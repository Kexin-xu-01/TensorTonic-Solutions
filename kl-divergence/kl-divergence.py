import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    """
    Returns the divergence as a float.
    """
    # Write code here
    p = np.asarray(p)
    q = np.asarray(q)

    q = np.where(q ==0, eps, q)

    p = np.where(p ==0, np.nan, p)

    return np.nansum(p * np.log(p/q))