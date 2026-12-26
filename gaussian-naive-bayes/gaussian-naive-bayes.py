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


    prior, means, variance = {}, {}, {}

    for c_x in c:
        X_c = X_train[y_train == c_x, :]
        mean = np.mean(X_c)
        var = np.var(X_c) + 1e-9
        prob_c = len(X_c) / len(X_train) 

        means[c_x] = mean
        variance[c_x] = var
        prior[c_x] = prob_c
    
    predictions = []
    
    for x_test in X_test:
        posteriors = []
        
        for c_x in c:
            # X_c = X_train[y_train == c_x, :]
            # mean = np.mean(X_c)
            # variance = np.var(X_c) + 1e-9
            # prob_c = len(X_c) / len(X_train)    
            
            posterior = np.log(prior[c_x]) + np.sum((-0.5 * np.log(2 * math.pi * variance[c_x])) - (x_test - means[c_x])**2 / 2 / (variance[c_x]))

            posteriors.append(posterior)

        posteriors = np.array(posteriors)
        prediction = c[np.argmax(posteriors)]
        predictions.append(prediction)

    return predictions

        
                                            

    

    
    
