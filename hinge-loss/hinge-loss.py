import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    l = margin - np.multiply(y_true, y_score)

    l = [max(0, i) for i in l]

    if reduction == "mean":
        return np.mean(l)

    if reduction == "sum":
        return sum(l)