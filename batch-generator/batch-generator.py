import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    rng = np.random.default_rng(seed)
    index = list(range(len(X)))
    rng.shuffle(index)

    X = [X[i] for i in index]
    y = [y[i] for i in index]

    output_X = []
    output_y = []
    #num_batches = math.floor(len(X) / batch_size) * batch_size
    for i in range(0, len(X), batch_size):
        batch_X = np.array(X[i:i+batch_size])
        batch_y = np.array(y[i: i+batch_size]) 
        
        if len(batch_X) < batch_size and drop_last:
            break

        yield batch_X, batch_y
        
    #     output_X.append(np.array(X[i:i+batch_size]))
    #     output_y.append(np.array(y[i: i+batch_size]))
    
    # if drop_last == True:
    #     if len(output_X[-1]) < batch_size:
    #         #print('remove', x)
    #         output_X.pop(-1)
    #         output_y.pop(-1)

    # batch = []
    # for x, y in zip(output_X, output_y):
    #     yield (x, y)

        

    

    