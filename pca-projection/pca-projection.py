import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here

    miu = np.mean(X,axis=0)
    X_c = X - miu
    N = len(X)
    covariance = X_c.T @ X_c / (N-1)
    return covariance, X_c

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """

    eigenvalues = np.linalg.eigvals(matrix)

    return np.sort(eigenvalues)
    
def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    # X: n x d
    covariance, X_c = covariance_matrix(X) # d x d

    eigenvalues = calculate_eigenvalues(covariance) # d 

    eigenvalues, eigenvectors = np.linalg.eig(covariance)
    print(eigenvalues)
    print(eigenvectors)

    print(eigenvectors[np.argsort(-eigenvalues)])
    top_k_eigenvectors = eigenvectors[:, np.argsort(-eigenvalues)][:, 0:k]
    print('top_k_eigenvectors shape', top_k_eigenvectors.shape) # d x k 
    print(top_k_eigenvectors)

    print(X_c) # n x d

    project = X_c @ top_k_eigenvectors

    return project # n x k
    
    