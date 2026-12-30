import numpy as np

def batch_norm_forward(x: list, gamma: list, beta: list, eps: float = 1e-5) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.asarray(x)
    print(x.shape)
    if len(x.shape) == 2:
        mean = np.mean(x, axis = 0)
        var = np.var(x, axis = 0)
        print(var.shape)
        beta = np.reshape(beta, (1,-1))
        gamma = np.reshape(gamma, (1,-1))

    if len(x.shape) == 4:
        mean = np.mean(x, axis = (0, 2, 3),keepdims=True)
        var = np.var(x, axis = (0, 2, 3),keepdims=True)
        print(var.shape)
        beta = np.reshape(beta, (1,-1,1,1))
        gamma = np.reshape(gamma, (1,-1,1,1))
        
    x = (x - mean) / (var + eps) ** 0.5
    y = gamma * x + beta
    return y