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
        for c_index,c in enumerate(centroids):
            c = np.array(c)
            d = np.linalg.norm(p - c)
            print("d", d, "p", p, "c", c)
            p_distance.append(d)
        print(p_distance)
        assignment.append(np.argmin(p_distance))
    print(assignment)

    return assignment