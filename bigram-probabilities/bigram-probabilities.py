import numpy as np

def bigram_probabilities(tokens: list) -> dict:
    """
    Returns a dictionary with vocab, counts, and probabilities.
    """
    # Write code here
    vocab = sorted(set(tokens))
    vocab_index = {}
    for v in vocab:
        vocab_index[v] = [i for i, x in enumerate(tokens) if x == v]
    idx_map = {key: i for i, key in enumerate(vocab_index)}

    counts = np.zeros((len(vocab), len(vocab)))

    for i in range(len(vocab)):
        word = vocab[i]
        for j in vocab_index[word]:
            if j < len(tokens)-1:
                adjacent_word = tokens[j+1]
                index_adjacent_word = idx_map.get(adjacent_word)
                counts[i,index_adjacent_word] +=1

    print(counts)
    counts_sum = counts.sum(axis=1, keepdims=True)

    prob = (counts + 1) / (counts_sum + len(vocab))

    return {"vocab": vocab, "counts": counts, "probabilities": prob}
        

    



    
    # counts = np.zeros((len(vocab), len(vocab)))
    # prob = np.zeros_like(counts)
    # matrix = np.ones((len(tokens), len(tokens)))
    # matrix = np.triu(matrix, k = 1)
    # mask = np.ones((len(tokens), len(tokens)))
    # mask = np.tril(mask, k = 1)
    # occurence_pairs = matrix * mask
    
    # for i in range(len(vocab)):
    #     word = vocab[i]
    #     count = vocab_index[word]
    #     print(word, count)
    #     print(occurence_pairs[count])
    #     row = np.array(occurence_pairs[[count]].sum(axis=1))
    #     print(row)
    #     print(row[count])
        

    
