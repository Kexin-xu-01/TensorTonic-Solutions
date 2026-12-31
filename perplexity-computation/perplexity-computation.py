import math

def perplexity(prob_distributions: list, actual_tokens: list) -> float:
    """
    Returns the sequence perplexity.
    """
    # Write code here
    log_prob = []

    for i in range(len(prob_distributions)):
        p = prob_distributions[i][actual_tokens[i]]
        log_prob.append(math.log(p))

    H = sum(log_prob)/len(log_prob) * (-1)
    return math.exp(H)