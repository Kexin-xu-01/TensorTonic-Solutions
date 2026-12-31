import numpy as np

def rnn_step_backward(dh: list, cache: list) -> dict:
    """
    Returns a dictionary with dx_t, dh_prev, dW, dU, and db.
    """
    # Write code here
    x_t, h_prev, h_t, W, U, b = cache
    W = np.array(W)
    U = np.array(U)
    x_t = np.array(x_t)
    h_prev = np.array(h_prev)
    h_t = np.array(h_t)
    b = np.array(b)

    dz = dh * (1 - np.square(h_t))

    dx_t = W.T @ dz

    dh_prev = U.T @ dz

    dW =  np.outer(dz, x_t)

    dU = np.outer(dz, h_prev)

    db = dz

    return {"dx_t": dx_t, "dh_prev": dh_prev, "dW": dW, "dU": dU,  "db": db}

    