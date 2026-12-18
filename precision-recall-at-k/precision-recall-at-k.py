def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here

    top_k = recommended[0:k]

    print(top_k)

    # topk_in_relevant = 0 
    # for i in top_k:
    #     if i in relevant:
    #         topk_in_relevant += 1 

    topk_in_relevant = sum(n in relevant for n in top_k)
    precision = topk_in_relevant / k 
    print(precision)

    recall = topk_in_relevant / len(relevant)

    return precision, recall