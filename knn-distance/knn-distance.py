import numpy as np

def knn_distance(X_train: list, X_test: list, k: int) -> np.ndarray:
    """
    Returns a NumPy array with shape (n_test, k).
    """
    # Write code here
    training_size = len(X_train)
    testing_size = len(X_test)
    X_train = np.array(X_train)
    X_test = np.array(X_test)


    if X_test.ndim ==1:
        X_test = np.expand_dims(X_test, axis=-1)

    if X_train.ndim ==1:
        X_train = np.expand_dims(X_train, axis=-1)

    print(X_train.shape)
    print(X_test.shape)

    X_test = X_test[: , np.newaxis, :] # test x train x features
    X_train = X_train[np.newaxis ,:,: ] # test x train x features

    print(X_train.shape)
    print(X_test.shape)

    diff = X_test - X_train
    print("diff", diff)
    print("diff_shape", diff.shape)

    norm = np.linalg.norm(X_test - X_train, axis = -1)
    print("norm", norm)
    print("norm_shape", norm.shape)

    sorted_index = np.argsort(norm,axis = -1)
    print("sorted_index", sorted_index)
    print("sorted_index_shape", sorted_index.shape)

    avaialble_index = min(training_size, k)
    pad = k - avaialble_index

    neighbours = sorted_index[:,0:avaialble_index]
    print(neighbours)
    print("neighbours shape", neighbours.shape)

    pad = np.full((testing_size, pad), -1) 
    print("Pad", pad)
    print("pad shape", pad.shape)

    output = np.concatenate([neighbours, pad], axis = 1)

    return output