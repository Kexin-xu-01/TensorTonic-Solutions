import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    # Write code here
    count = []
    for i in vocab:
        count.append(tokens.count(i))

    return count
    