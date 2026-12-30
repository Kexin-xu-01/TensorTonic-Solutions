import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    x = np.array(x)

    if rng != None:
        mask = rng.random(x.shape)
    else:
        mask = np.random.random(x.shape)

    print(mask)

    drop = mask < p

    print(drop)

    dropout_pattern = np.where(mask < p, 0, 1 / (1 - p))
    print(dropout_pattern )

    output = x * dropout_pattern

    return output, dropout_pattern