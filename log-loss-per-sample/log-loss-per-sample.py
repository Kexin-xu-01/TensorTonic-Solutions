import math
import numpy as np

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    # Write code here
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)
    #p = np.min(np.max(eps, y_pred), 1- eps)
    p = np.clip(y_pred, eps, 1- eps)

    return -1 * (y_true * np.log(p) + (1 - y_true) * np.log(1-p))