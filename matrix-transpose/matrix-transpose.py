import numpy as np
import itertools

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    dim_1 = len(A)
    dim_2 = len(A[0])
    array = np.empty(shape=(dim_2, dim_1), dtype='float')
    
    #for i,j in zip(range(dim_1),range(dim_2)):
    # for i in range(dim_1):
    #     for j in range(dim_2):
    for i,j in itertools.product(range(dim_1), range(dim_2)):
            array[j,i] = A[i][j]

    return array


