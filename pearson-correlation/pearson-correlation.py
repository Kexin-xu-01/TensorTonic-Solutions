import numpy as np


def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """

    miu = np.mean(X,axis=0)
    X_c = X - miu
    N = len(X)

    covariance = X_c.T @ X_c / (N-1)
    return covariance

    
def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here

    covariance = covariance_matrix(X)
    print(covariance)
    
    X = np.asarray(X)
    feature_std = np.std(X, axis = 0, ddof = 1)
    
    std_product = np.outer(feature_std, feature_std)

    print(std_product)

    correlation = covariance / std_product

    return correlation
    
    