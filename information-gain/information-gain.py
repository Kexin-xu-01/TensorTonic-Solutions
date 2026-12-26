import numpy as np


def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    # Write code here
    y = np.array(y)
    split_mask = np.array(split_mask)
    y_left = y[split_mask]
    y_right = y[~split_mask]

    print(y_left)
    print(y_right)

    def calculate_entropy(y):
        _, count = np.unique(y, return_counts = True)
        proportion = count / len(y)
        return -sum(proportion * np.log2(proportion))

    info_gain = calculate_entropy(y) - len(y_left) / len(y) * calculate_entropy(y_left) - len(y_right) / len(y) * calculate_entropy(y_right) 

    return info_gain