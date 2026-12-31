import numpy as np

def apply_causal_mask(scores: np.ndarray, mask_value: float = -1e9) -> np.ndarray:
    """
    Returns a causally masked NumPy array matching the shape of scores.
    """
    # Write code here
    output = np.copy(scores)

    for i in range(scores.shape[-2]):
        for j in range(scores.shape[-1]):
            if j > i:
                output[..., i,j] = mask_value

    return output
    