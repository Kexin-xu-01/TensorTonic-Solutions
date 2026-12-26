import numpy as np
from scipy import stats as st
def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    # Write code here
    predictions = np.array(predictions)
    print(predictions)

    return st.mode(predictions, axis = 0).mode