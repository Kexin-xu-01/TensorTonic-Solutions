import numpy as np

def classification_metrics(y_true: list[int], y_pred: list[int], average: str = "micro", pos_label: int = 1) -> dict:
    """
    Returns a dictionary containing accuracy, precision, recall, and f1. Rounding to six decimals is optional.
    """
    # Write code here

    TP = []
    FP = []
    FN = []
    TN = []
    count = []
    selected = 0

    for c_pos, c in enumerate(set(y_true)):
        print("class", c)
        TP_c = 0
        FN_c = 0
        FP_c = 0
        TN_c = 0
        count_c = 0

        if c == pos_label:
            selected = c_pos
        
        for i in range(len(y_true)):
            if y_true[i] == c and y_pred[i] == c:
                TP_c += 1
    
            elif y_true[i] == c and y_pred[i] != c:
                FN_c += 1
    
            elif y_true[i] !=c and y_pred[i] == c:
                FP_c += 1

            elif y_true[i] !=c and y_pred[i] != c:
                TN_c += 1

            if y_true[i] == c:
                count_c += 1

            
        TP.append(TP_c)
        FN.append(FN_c)
        FP.append(FP_c)
        TN.append(TN_c)
        count.append(count_c)
        
    TP = np.array(TP)
    FN = np.array(FN)
    FP = np.array(FP)
    TN = np.array(TN)
    count = np.array(count)
    
    P = TP / (TP + FP)
    R = TP / (TP + FN)
    f1 = 2 * P * R / (P + R)
    accuracy = TP / (TP + FN)

    P = np.nan_to_num(P, 0)
    R = np.nan_to_num(R, 0)
    f1 = np.nan_to_num(f1, 0)
    accuracy = np.nan_to_num(accuracy, 0)
    

    if average == "macro":
        precision = np.mean(P)
        recall = np.mean(R)
        f1 = np.mean(f1)
    
    if average == "weighted":
            
        c, count = np.unique(np.array(y_true), return_counts = True)
        print(c, count)
    
        count = np.array(count)
        # TP = TP * count
        # FP = FP * count
        # TN = TN * count
        # FN = FN * count

        P = TP / (TP + FP)
        R = TP / (TP + FN)
        f1 = 2 * P * R / (P + R)
        # TP_total = TP @ count.T
        # FP_total = FP @ count.T
        # TN_total = TN @ count.T
        # FN_total = FN @ count.T
    
        # print(TP_total, FP_total, FN_total)
        # if (TP_total + FP_total) == 0:
        #     P = 0
        # else:
        #     P = TP_total / (TP_total + FP_total)

        # if (TP_total + FN_total) == 0:
        #     R = 0
        # else:
        #     R = TP_total / (TP_total + FN_total)
        # f1 = 2 * P * R / (P + R)

        precision = np.sum(P * count) / len(y_pred)
        recall = np.sum(R * count) / len(y_pred)
        f1 = np.sum(f1 * count)/ len(y_pred)

    if average == "micro":
        TP = np.sum(TP)
        FP = np.sum(FP)
        TN = np.sum(TN)
        FN = np.sum(FN)

        P = TP / (TP + FP)
        R = TP / (TP + FN)
        f1 = 2 * P * R / (P + R)

        precision = P
        recall = R
        f1 = f1
    
    accuracy = np.sum(TP) / len(y_pred)

    if average == "binary":
        if (TP[selected] + FP[selected]) == 0:
            P = 0
        else:
            P = TP[selected] / (TP[selected] + FP[selected])

        if  (TP[selected] + FN[selected]) == 0:
            R = 0
        else:   
            R = TP[selected] / (TP[selected] + FN[selected])
            
        f1 = 2 * P * R / (P + R)

        precision = P
        recall = R
        f1 = f1

    
    return { "accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1}