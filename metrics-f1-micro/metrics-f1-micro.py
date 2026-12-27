#import numpy as np

def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    # Write code here
    # y_true = np.array(y_true)
    # y_pred = np.array(y_pred)
    # TP = sum(y_true == y_pred)
    # print(sum(TP))
    TP = 0
    FP = 0
    FN = 0

    for c in set(y_true):
        for i in range(len(y_true)):
            if y_true[i] == c and y_pred[i] == c:
                TP += 1
    
            elif y_true[i] == c and y_pred[i] != c:
                FN += 1
    
            elif y_true[i] !=c and y_pred[i] == c:
                FP += 1

    return 2 * TP / (2 * TP + FP + FN)