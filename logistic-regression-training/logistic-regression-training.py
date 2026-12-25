import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    # Write code here
    D = X.shape[1]
    # X: n, d

    w = np.zeros([D, ]) # w: d 
    b = 0

    for i in range(steps):

        p = _sigmoid(X @ w + b) # n, d * d, => p: n 
        print("p", p )

        L = -np.mean( y * np.log(p) + (1-y) * np.log(1-p))
        print("loss", L )

        grad_w = np.divide(X.T @ (p - y), len(y))  #  (d,n) * n, 
        print("grad_w", grad_w)

        grad_b = np.mean(p - y) # scalar
        print("grad_b", grad_b)

        w -= lr * grad_w
        b -= lr * grad_b


    return w,b


    

    