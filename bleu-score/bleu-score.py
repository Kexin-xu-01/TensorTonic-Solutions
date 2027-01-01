import math
from collections import Counter
def find_ngrams(input_list, n):
    return zip(*[input_list[i:] for i in range(n)])
    
def bleu_score(candidate: list, reference: list, max_n: int) -> float:
    """
    Returns the unsmoothed BLEU score.
    """
    if candidate == []:
        return 0
        
    p =[]
    for n in range(1, max_n+1):
        c_count = Counter(find_ngrams(candidate, n))
        r_count = Counter(find_ngrams(reference, n))
        print(c_count)
        print(r_count)
        c_count_total = sum(c_count.values())
        for key in c_count:
            if r_count[key] < c_count[key]:
                c_count[key] = r_count[key]

        print(c_count)
        p_n = sum(c_count.values())/ c_count_total
        p.append(p_n)

    print(p)
    p = np.array(p)
    if 0 in p:
        return 0

    if len(candidate) >= len(reference):
        BP = 1
    else:
        BP = np.exp(1- len(reference)/len(candidate))

    BLEU = BP * np.exp(np.mean(np.log(p)))

    return BLEU