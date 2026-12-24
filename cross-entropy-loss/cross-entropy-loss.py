import numpy as np
import math

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    # Write code here
    L = []
    for y, p in zip(y_true, y_pred):
        print(p[y])
        L.append(-math.log(p[y]))

    return np.mean(L)
            
        
    
    