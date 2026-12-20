import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here

    matrix = np.asarray(matrix)
    matrix_abs = np.abs(matrix)
    matrix_squared = np.square(matrix)
    
    if norm_type == "l1":
        norm = np.sum(matrix_abs, axis = axis)
        if axis == 1:
            norm = np.atleast_2d(norm).T
        normalised = matrix / norm

    if norm_type == "l2":
        
        sum_squares = np.sum(matrix_squared, axis = axis)
        norm = np.sqrt(sum_squares)

        if axis == 1:
            norm = np.atleast_2d(norm).T
        normalised = matrix / norm
        

    if norm_type == "max":
        norm = np.max(matrix_abs, axis = axis)

        if axis == 1:
            norm = np.atleast_2d(norm).T
        normalised = matrix / norm
    
    normalised = np.nan_to_num(normalised)
    
    return normalised