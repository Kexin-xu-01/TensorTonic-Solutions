import numpy as np

def silhouette_score(X: list, labels: list[int]) -> float:
    """
    Returns the mean Silhouette Score as a Python float.
    """
    # Write code here
    
    X = np.array(X)
    
    X_1 = X[np.newaxis, :, :]
    X_2 = X[: ,np.newaxis, :]

    distance = np.linalg.norm(X_1 - X_2, axis = -1)

    mask = (labels[ :, np.newaxis] == labels[np.newaxis, :])

    mask_false_na = np.where(mask == False, np.nan, mask)
    identity = np.eye(X.shape[0])

    mask_false_diagnosal_na = np.where(identity == 1, np.nan, mask_false_na)
    
    a = np.nanmean(distance * mask_false_diagnosal_na, axis = -1)

    print(a)

    #print(a.shape)

    #print(mask)

    distance_to_class = np.zeros((X.shape[0], len(set(labels))))
    count = 0 

    for c in set(labels):
        index = np.where(labels==c)
        
        print("class", c, "index", index)

        class_mask = np.full((X.shape[0], X.shape[0]), False) 
        class_mask[ :,index] = True
        class_mask[index ,:] = False
        class_mask_false_na = np.where(class_mask == False, np.nan, class_mask)
        #print(class_mask)

        c = np.nanmean(distance * class_mask_false_na, axis = -1)
        #print(c)

        mean_c = np.nanmean(c)

        distance_to_class[: ,count] = c 

        count += 1
    
    distance_to_class = np.where(distance_to_class == 0, np.nan, distance_to_class)

    #print(distance_to_class)

    b = np.nanmin(distance_to_class, axis = 1)
    print(a)
    print(b)

    s = (b - a) / np.maximum(a, b)
    
    return np.mean(s)

    

    

    
    

    
    
    