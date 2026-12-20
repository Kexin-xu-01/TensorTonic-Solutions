import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here

    average = np.mean(x)
    x = np.asarray(x)

    variance = sum(np.square(x - average)) / (len(x) - 1)
    sd = np.sqrt(variance)
    return{"variance": variance, "standard_deviation": sd}