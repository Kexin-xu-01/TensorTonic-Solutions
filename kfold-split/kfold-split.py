import numpy as np
import math

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    output = []
    sample = list(range(N))
    print(sample)

    if shuffle == True:
        rng = np.random.default_rng(seed)
        rng.shuffle(sample)
        print(sample)

    group_num = math.floor(N/k)

    index = list(range(N))
    split = [(group_num + 1)] * (N%k) + [group_num] * (k - N%k)

    print(split)
    partition = []
    count = 0 
    for num in split:   
        partition.append(sample[count:count+num])
        count += num

    print(partition)

    for x in partition:
        train = [s for s in sample if s not in x]
        output.append({"train_idx": train, "val_idx":x})

    return output