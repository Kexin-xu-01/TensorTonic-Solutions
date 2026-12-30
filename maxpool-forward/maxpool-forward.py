import numpy as np

def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """
    # Write code here
    X = np.array(X)
    H,W = X.shape

    H_out = (H - pool_size) // stride + 1
    W_out = (W - pool_size) // stride + 1
    print("(H_out,W_out", H_out, W_out)

    output = np.zeros((H_out, W_out))

    for i in range(H_out):
        for j in range(W_out):
            x1 = i*stride
            x2 = i*stride+pool_size
            y1 = j*stride
            y2 = j*stride+pool_size
            patch = X[x1:x2, y1:y2]
            print(x1, x2, y1, y2)
            
            print(patch)
            print("max", np.max(patch))
            output[i,j] = np.max(patch)

    return output