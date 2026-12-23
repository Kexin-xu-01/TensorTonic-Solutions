import numpy as np

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    """
    Returns a dictionary with X_train, X_test, y_train, and y_test.
    """
    # Write code here
    train_index_list = []
    test_index_list = []

    rng = np.random.default_rng(seed)
       
    y_set = set(sorted(y))
    for i in y_set:
        class_count = y.count(i)
        print(i, class_count)
        num_test = round(class_count * test_size)
        print('num_test', num_test)
        class_index = [x for x,j in enumerate(y) if j == i]   
        rng.shuffle(class_index)
        print('class_index', class_index)
        test_index = class_index[0:num_test]
        train_index = class_index[num_test:]
        train_index_list += train_index
        test_index_list +=test_index

    print(train_index_list)
    print(test_index_list)

    X_train = [X[i] for i in sorted(train_index_list)]
    X_test =[X[i] for i in sorted(test_index_list)]
    y_train =[y[i] for i in sorted(train_index_list)]
    y_test =[y[i] for i in sorted(test_index_list)] 
    

    output = {"X_train": np.array(X_train), 
              "X_test":np.array(X_test), 
              "y_train": np.array(y_train), 
              "y_test": np.array(y_test)}

    return output