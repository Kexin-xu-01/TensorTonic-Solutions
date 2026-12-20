from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here

    mean = np.mean(x)

    sort_x = sorted(x)
    if len(x) %2 == 1:
        print('x is odd, take value at position', len(x) // 2)# 3, 5 
        median = sort_x[len(x) // 2] 
    else:
        print('x is even, take the average of position', len(x) // 2-1, 'and', len(x) // 2)
        median = (sort_x[len(x) // 2] + sort_x[len(x) // 2-1]) / 2

    count = Counter(sort_x)

    mode = count.most_common()[0][0]
    
    return {"mean": mean, "median": median, "mode": mode}