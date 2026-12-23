import numpy as np

def adamw_step(w: list, m: list, v: list, grad: list, lr: float = 0.001, beta1: float = 0.9, beta2: float = 0.999, weight_decay: float = 0.01, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with new_w, new_m, and new_v.
    """
    # Write code here
    m = np.multiply(m, beta1) + np.multiply((1-beta1), grad)
    v = np.multiply(beta2, v) + np.multiply((1-beta2), np.square(grad))
    w = w - lr * m / (v**0.5 + eps) - np.multiply(lr * weight_decay, w)
    return {"new_w": w, "new_m": m, "new_v":v}