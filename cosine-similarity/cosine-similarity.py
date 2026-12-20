import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.asarray(a)
    b = np.asarray(b)

    dot_product = sum(a*b)

    norm_a = np.sqrt(sum(np.square(a)))
    norm_b = np.sqrt(sum(np.square(b)))

    if norm_a == 0 or norm_b == 0:
        cosine = 0
    else:
        cosine = dot_product / norm_a / norm_b

    return cosine