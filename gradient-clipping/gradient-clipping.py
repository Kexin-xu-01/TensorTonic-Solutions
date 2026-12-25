import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    # Write code here
    g = np.array(g)
    g2 = np.sqrt(np.sum(np.square(g)))

    if g2 <= max_norm:
        g_clip = g

    if g2 > max_norm:
        g_clip = g * max_norm / g2

    return np.array(g_clip)