import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    if num_classes == None:
        K = max(y) + 1
    else:
        K = num_classes

    Y = np.zeros([len(y), K])

    for i,x in enumerate(y):
        Y[i,x] = 1 

    return Y 