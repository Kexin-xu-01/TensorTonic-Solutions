import numpy as np
import torch

def gru_cell_forward(x: list, h_prev: list, params: dict) -> np.ndarray:
    """
    Returns the updated hidden state as a NumPy array matching the shape of h_prev.
    """
    # Write code here
    x = np.array(x)
    h_prev = np.array(h_prev)

    def sigmoid(z):
        return 1/(1 + np.exp(-z))
    
    z = sigmoid(x @ params["Wz"] + h_prev @ params["Uz"] + params["bz"])
    r = sigmoid(x @ params["Wr"] + h_prev @ params["Ur"] + params["br"])
    h = np.tanh(x @params["Wh"] + (r * h_prev) @ params["Uh"] + params["bh"])

    h = (1-z) * h_prev + z * h

    return h