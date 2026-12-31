import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    if seqs == []:
        return np.empty((0,0), dtype = "int")
    else: 
        if max_len:
            length = max_len
        else:
            length =  max([len(x) for x in seqs])
    
        print(length)
    
        for n in range(len(seqs)):
            while len(seqs[n]) < length:
                seqs[n] = seqs[n] + [pad_value]
            seqs[n] = seqs[n][:length]

        
    
        return seqs
            
    