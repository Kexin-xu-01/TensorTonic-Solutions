import numpy as np

def global_avg_pool(x: list) -> np.ndarray:
    """
    Returns a spatially averaged NumPy array with shape (C,) or (N, C).
    """
    # Write code here
    x = np.array(x)
    gap = np.mean(x, axis = (-1,-2))
    return gap