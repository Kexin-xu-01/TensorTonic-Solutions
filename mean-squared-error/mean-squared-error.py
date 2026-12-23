import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    squares = [(i-j)**2 for i,j in zip(y_pred, y_true)]
    return np.mean(squares)