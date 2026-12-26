import numpy as np 
def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    # Write code here
    assignment = []
    for p_index, p in enumerate(points):
        p = np.array(p)
        p_distance = []
        for c in centroids:
            c = np.array(c)
            d = np.linalg.norm(p - c)
            p_distance.append(d)
        assignment.append(np.argmin(p_distance))

    return assignment