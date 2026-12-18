import numpy as np
import math 

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    num_classes = len(set(y))

    entropy = 0

    for c in set(y):
        num_c = sum(i == c for i in y)
        frac_c = num_c / len(y)
        entropy += frac_c * math.log(frac_c, 2)

    return -1 * entropy
        