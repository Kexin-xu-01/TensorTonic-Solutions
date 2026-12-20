import numpy as np

def initialize_mcts_edges(policy_logits: np.ndarray, legal_mask: np.ndarray) -> dict:
    """
    Returns: N as an int64 array; W, Q, and P as float64 arrays in a dictionary.
    """
    
    legal_logits = policy_logits * legal_mask

    print(legal_logits)

    legal_logits = np.where(legal_mask == False, np.nan, legal_logits)

    max_logits = np.nanmax(legal_logits)

    print(max_logits)

    print(legal_logits)

    print(legal_logits - max_logits) 

    P = np.exp(legal_logits - max_logits) / np.nansum(np.exp(legal_logits - max_logits))

    P = np.nan_to_num(P)

    N = np.zeros(policy_logits.shape, dtype = 'int64')
    Q = np.zeros(policy_logits.shape, dtype = 'float64')
    W = np.zeros(policy_logits.shape, dtype = 'float64')
    
    return {"N": N, "W": W, "Q": Q, "P": P}
