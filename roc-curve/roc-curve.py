import numpy as np

def roc_curve(y_true: list, y_score: list) -> dict:
    """
    Returns a dictionary with fpr, tpr, and thresholds.
    """
    # Write code here
    fpr = [0]
    tpr = [0]
    threshold = [np.inf]

    y_true = np.array(y_true)
    y_score = np.array(y_score)

    sorted_index = (np.argsort(-y_score))

    y_true = y_true[sorted_index]
    y_score = y_score[sorted_index]

    P = np.sum(y_true == 1)
    N = np.sum(y_true == 0)
    for y, score in zip(y_true, y_score):
        if score in threshold:
            continue
        threshold.append(score)
        pred = [0 if i < score else 1 for i in y_score]
        TP = np.sum((y_true + pred) == 2)
        FP = 0
        for i in range(len(y_score)):
            if y_true[i] == 0 and pred[i] == 1:
                FP += 1

        TPR = TP / P
        FPR = FP/N

        fpr.append(FPR)
        tpr.append(TPR)
         
    return {"fpr": fpr, "tpr": tpr, "thresholds": np.array(threshold)}