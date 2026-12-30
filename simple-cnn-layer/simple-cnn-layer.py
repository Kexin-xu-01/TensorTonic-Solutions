import numpy as np

def conv2d(x: list, W: list, b: list) -> np.ndarray:
    """
    Returns the convolved batch as a floating-point NumPy array.
    """
    # Write code here
    x = np.array(x)
    W = np.array(W)
    b = np.array(b)

    N, C_in, H, w = x.shape
    C_out, _, KH, KW = W.shape

    y = np.zeros((N, C_out, H-KH+1, w-KW+1))
    print("y_shape", y.shape)

    print("X_shape", x.shape)
    print("W_shape", W.shape)

    for u in range(H-KH+1):
        for v in range(w-KW+1):
            area = x[:, :, u:u+KH, v:v+KW]
            print(area.shape)
            area = area[:,None, :, :, :]
            y[:, :, u,v] = np.sum(area * W[None,:,:,:,:], axis = (2,3,4)) + b

    return y
            

    