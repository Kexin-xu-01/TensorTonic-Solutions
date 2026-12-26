def gini_impurity(y_left, y_right) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here

    def compute_gini(y):
        if len(y) == 0:
            gini = 0
        else:
            #count = np.array([y.count(i) for i in set(y)]) 
            _, count = np.unique(y, return_counts = True)
            gini = 1 - np.sum(np.square(count/len(y)))
        return gini
        
    N = len(y_left) + len(y_right)
    if N == 0:
        gini_split = 0
    else:
        gini_split = compute_gini(y_left) * len(y_left) / N + compute_gini(y_right) * len(y_right) / N

    return gini_split
    
    
def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold.
    """
    # Write code here


    X = np.array(X) # n x d
    y = np.array(y)
    #threshold = np.mean(X, axis = 0)
    threshold = np.zeros([X.shape[1],X.shape[0]-1]) # d x (n-1)
    gini_array = np.zeros([X.shape[1],X.shape[0]-1])
    
    for val in range(X.shape[1]): # d
        ranked = sorted(X[:, val])

        for i in range(len(ranked)-1):
            if ranked[i] == ranked[i+1]:
                gini_array[val, i] = 1
                continue
            t = (ranked[i] +ranked[i+1]) / 2
            threshold[val, i] = t
            
            mask = X[:, val] <= t

            left = y[mask]
            right = y[~mask]
            gini = gini_impurity(left, right)
            gini_array[val, i] = gini

            if t == 1:
                print(mask)
    
    print(threshold) 
    print(gini_array)

    #index = np.argmin(gini_array)
    index = np.unravel_index(gini_array.argmin(), gini_array.shape)
    print(index)
    
    return index[0], threshold[index]
        
        

    