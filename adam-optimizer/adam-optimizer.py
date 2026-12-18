import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """

    m = np.multiply(beta1,m) + np.multiply((1 - beta1),grad)

    v = np.multiply(beta2,v) + np.multiply((1 - beta2), np.power(grad, 2))

    m_hat = np.divide(m, (1 - np.power(beta1, t)))

    v_hat = np.divide(v, (1- np.power(beta2, t)))

    param = param - np.divide(np.multiply(lr, m_hat), (np.sqrt(v_hat) + eps))

    return [param, m, v]