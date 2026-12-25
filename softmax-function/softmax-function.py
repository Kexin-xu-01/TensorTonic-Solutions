import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    # Write code here
    
    x = np.array(x)
    x_orig = x 
    if x.ndim == 1:
        x = np.expand_dims(x, axis = 0)
    # m = np.max(x, axis = 1)
    # m = np.expand_dims(m, axis = 1)
    m = np.max(x, axis = 1, keepdims= True)
    
    exp = np.exp(np.subtract(x, m))

    # exp_sum = np.sum(exp,axis = 1)
    # exp_sum = np.expand_dims(exp_sum, axis = 1)
    exp_sum = np.sum(exp,axis = 1, keepdims=True)
    output = exp/exp_sum

    if x_orig.ndim == 1:
        output = np.reshape(output, x_orig.shape)

    return output