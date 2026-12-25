import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.array(x)
    print(np.divide(x, (2**0.5)))
    erf = np.vectorize(math.erf)
    print(erf(np.divide(x, (2**0.5))))
    
    return (erf(np.divide(x, (2**0.5))) + 1) * x / 2