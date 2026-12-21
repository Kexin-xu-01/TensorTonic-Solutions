import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    if np.linalg.det(A) == 0:
        return None
    else:
        A = np.array(A)
        I = np.eye(len(A))
        mat = np.concatenate((A, I), axis=1)

        for i in range(len(A)):

            pivot_index = np.argmax(abs(mat[i:,i])) + i # find what is teh largest absolute entry in column 1
            mat[[i, pivot_index], :] = mat[[pivot_index, i], :] # swap the rows to make sure row 1 has the largest absolute value in col 1 

            print(mat)
            mat[i,:] = mat[i,:] / mat[i,i] # divive row 1 by that number to make 1 in position [0,0]
            print(mat)

            for j in range(0,len(A)):
                if j != i:

                    mat[j,:] = mat[j, :] - (mat[j,i]  * mat[i, :]) # clear column 1 row 2 to be 0
                    print(mat)

        inverse = mat[:, len(A):]
        

        return inverse
