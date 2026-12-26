import math
import numpy as np

def gaussian_naive_bayes(X_train: list, y_train: list, X_test: list) -> list:
    """
    Returns a predicted class label for every test sample.
    """
    y_train = np.array(y_train) # n
    X_train = np.array(X_train) # n x j

    
    c, counts = np.unique(y_train, return_counts = True)
    prob_c_all = counts / len(y_train)

    predictions = []
    #posteriors = np.zeros([len(X_test), len(c)])

    for x_test in X_test:
        posteriors = []
        
        for c_x in c:
            X_c = X_train[y_train == c_x, :]
            mean = np.mean(X_c)
            variance = np.var(X_c) + 1e-9
            prob_c = len(X_c) / len(X_train)
            
            
            posterior = np.log(prob_c) + np.sum((-0.5 * np.log(2 * math.pi * variance)) - (x_test - mean)**2 / 2 / (variance))

            print("posterior", posterior)
            posteriors.append(posterior)

        print(posteriors)  
        posteriors = np.array(posteriors)
        prediction = c[np.argmax(posteriors)]
        predictions.append(prediction)

    return predictions

        
                                            

    

    
    
