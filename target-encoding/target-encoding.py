import numpy as np

def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here

    encoding = []
    for var in categories:
        index = [i for i, x in enumerate(categories) if x == var] 
        print(index)

        targets = np.asarray(targets)
        
        mean = np.mean(targets[index])
        encoding.append(mean)

    return encoding
