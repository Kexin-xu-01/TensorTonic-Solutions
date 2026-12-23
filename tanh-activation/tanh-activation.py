import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    return np.divide((np.exp(x) - np.exp(np.multiply(-1,x))), (np.exp(x) + np.exp(np.multiply(-1,x))))