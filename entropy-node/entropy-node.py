import numpy as np
import math 

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here

    # entropy = 0

    # for c in set(y):
    #     num_c = sum(i == c for i in y)
    #     frac_c = num_c / len(y)
    #     entropy += frac_c * math.log(frac_c, 2)

    # return -1 * entropy

    print(np.unique(y, return_counts = True))

    classes, num_each_class = np.unique(y, return_counts = True)
    frac_each_class = num_each_class / len(y)

    return -sum(frac_each_class * np.log2(frac_each_class))

    
        