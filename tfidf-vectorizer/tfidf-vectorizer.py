import math
from collections import Counter
import numpy as np

def tfidf_vectorizer(documents: list[str]) -> dict:
    """
    Returns a dictionary with tfidf_matrix and vocabulary.
    """
    tokenised = [str.lower().split() for str in documents]
    N = len(documents)

    tokens = sorted(set(sum(tokenised, [])))
    token_index = {token: index for index, token in enumerate(tokens)}

    count = np.zeros((N, len(tokens)))
    tf = np.zeros_like(count)

    for d, entry in enumerate(tokenised):
        counter = Counter(entry)
        token_count = sum(counter.values())
        for keys in counter:     
            t = token_index[keys]
            tf[d,t] = counter[keys] / token_count

    df = np.where(tf>0, 1, 0).sum(axis=0)
    idf = np.log(N/df)
    tfidf = tf * idf
    return {"tfidf_matrix": tfidf, "vocabulary": tokens}


            
        
        
        

    