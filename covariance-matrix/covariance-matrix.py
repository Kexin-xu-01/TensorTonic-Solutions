import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here

    miu = np.mean(X,axis=0)

    print(miu)

    
    X_c = X - miu

    print(X_c)


    N = len(X)

    print(X_c.T)

    covariance = X_c.T @ X_c / (N-1)
    return covariance