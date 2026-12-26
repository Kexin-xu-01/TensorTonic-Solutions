import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here

    def compute_gini(y):
        if len(y) == 0:
            gini = 0
        else:
            count = np.array([y.count(i) for i in set(y)])   
            gini = 1 - np.sum(np.square(count/len(y)))
        return gini
        
    N = len(y_left) + len(y_right)
    if N == 0:
        gini_split = 0
    else:
        gini_split = compute_gini(y_left) * len(y_left) / N + compute_gini(y_right) * len(y_right) / N

    return gini_split