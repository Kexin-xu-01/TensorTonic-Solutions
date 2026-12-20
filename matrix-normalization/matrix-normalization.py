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
        print('norm', norm)
        if axis == 0 or axis == None: 
            normalised = matrix / norm
        if axis == 1:
            norm = np.atleast_2d(norm).T
            normalised = matrix / norm

    if norm_type == "l2":
        
        sum_squares = np.sum(matrix_squared, axis = axis)
        print('sum of squares', sum_squares)
        norm = np.asarray(np.sqrt(sum_squares))
        print('norm', norm)

        if axis == 0 or axis == None:
            normalised = matrix / norm
        if axis == 1:
            norm = np.atleast_2d(norm).T
            print('norm transposed', norm)
            normalised = matrix / norm
        

    if norm_type == "max":
        norm = np.max(matrix_abs, axis = axis)
        print('norm', norm)
        if axis == 0 or axis == None:
            normalised = matrix / norm
        if axis == 1:
            norm = np.atleast_2d(norm).T
            normalised = matrix / norm
    
    normalised = np.nan_to_num(normalised)
    
    return normalised