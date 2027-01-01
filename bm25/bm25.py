import math
from collections import Counter
import numpy as np

def bm25_score(query_tokens: list[str], docs: list[list[str]], k1: float = 1.2, b: float = 0.75) -> np.ndarray:
    """
    Returns a NumPy array with one score per document.
    """
    # Write code here

    N = len(docs)

    token_index = {token: index for index, token in enumerate(set(query_tokens))}

    count = np.zeros((N, len(query_tokens)))
    tf = np.zeros_like(count) # N x |Q|
    D = []

    for d, entry in enumerate(docs):
        counter = Counter(entry)
        token_count = sum(counter.values())
        D.append(token_count)
        for keys in query_tokens:     
            t = token_index[keys]
            tf[d,t] = counter[keys]

    df = np.where(tf>0, 1, 0).sum(axis=0)

    idf = np.log((N-df+0.5) / (df + 0.5) + 1)
    D = np.array(D)

    k_term = k1* (1- b + b * D / np.mean(D))
    k_term = np.nan_to_num(k_term, 0)

    score = idf * tf * (k1 + 1) / (tf +k_term[:, None])
    score = np.nan_to_num(score, 0)

    return score.sum(axis = 1)

    



    
    