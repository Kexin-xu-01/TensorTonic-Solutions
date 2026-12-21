import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    index = np.random.default_rng(seed)

    sampled_mean = []
    for n in range(n_bootstrap):
        sampled_list = []
        for m in range(len(x)):
            random = index.integers(low=0, high=len(x))
            sampled_list.append(x[random])
        sampled_mean.append(sum(sampled_list) / len(sampled_list))

    print(np.shape(sampled_list))
    print(sum(sampled_list) / len(sampled_list))
    print(np.shape(sampled_mean))
    sampled_mean = sorted(sampled_mean)
    bootstrap_mean = sum(sampled_mean) / n_bootstrap

    #print(set(sampled_mean))

    alpha = (1 - ci) / 2

    lower_bound = alpha
    upper_bound = 1 - alpha

    # lower = sampled_list[round(len(sampled_list) * lower_bound)]
    # upper = sampled_list[round(len(sampled_list) * upper_bound)]

    lower = np.quantile(sampled_mean, lower_bound)
    upper = np.quantile(sampled_mean, upper_bound)

    return{"bootstrap_mean": bootstrap_mean, "lower": lower, "upper": upper}