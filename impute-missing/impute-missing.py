import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    X = np.array(X)
    print(X)

    if len(X.shape) == 1:
        if np.isnan(X).all() == True:
            X = 0
        else:
            if strategy == "mean":
                mean = np.nanmean(X)
                print(mean)
                X = np.nan_to_num(X, nan = mean)

            if strategy == "median":
                median = np.nanmedian(X)
                print(median)
                X = np.nan_to_num(X, nan = median)        
        
    else:

        for col in range(X.shape[-1]):
            print(col)
            print(X[: , col])
            if np.isnan(X[: , col]).all() == True:
                X[: , col] = 0
            else:
                if strategy == "mean":
                    mean = np.nanmean(X[: , col])
                    print(mean)
                    X[: , col] = np.nan_to_num(X[: , col], nan = mean)
    
                if strategy == "median":
                    median = np.nanmedian(X[: , col])
                    print(median)
                    X[: , col] = np.nan_to_num(X[: , col], nan = median)

    return X 