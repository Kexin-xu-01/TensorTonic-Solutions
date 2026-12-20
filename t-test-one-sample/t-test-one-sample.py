import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    std = np.std(x, ddof = 1)

    t = (np.mean(x) - mu0) / std * np.sqrt(len(x))

    return t