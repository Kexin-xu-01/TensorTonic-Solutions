import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here

    # matrix = np.asarray(matrix)
    # a = matrix[0][0]
    # b = matrix[0][1]
    # c = matrix[1][0]
    # d = matrix[1][1]

    # sqrt = np.sqrt((a + d)**2 - 4 * (a*d - b*c))

    # eigen_value_1 = (a + d + sqrt) / 2 
    # eigen_value_2 = (a + d - sqrt) / 2 

    # return np.sort(np.array([eigen_value_1, eigen_value_2]))

    eigenvalues = np.linalg.eigvals(matrix)

    return np.sort(eigenvalues)