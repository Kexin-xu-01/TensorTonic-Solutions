import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    mean = np.mean(X, axis = axis)
    std = np.std(X, axis = axis, ddof = 0)
    std = np.asarray([0 if s <= eps else s for s in std])

    if axis == 0: 
        z = (X - mean) / (std)

    if axis == 1:
        z = (X - np.expand_dims(mean, axis = 0).T) / (np.expand_dims(std, axis = 0).T)
        z = np.nan_to_num(z)
    print(std <= eps)
    print(z)
    z[:, std <= eps] = 0
    return z