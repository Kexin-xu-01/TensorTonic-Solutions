import numpy as np

def k_means_centroid_update(points: list, assignments: list, k: int) -> list:
    """
    Returns one updated centroid for each cluster.
    """
    # Write code here
    new_centroid = []
    for i in range(0,k):
        index = [ind for ind, x in enumerate(assignments) if x ==i]
        print('index', index)
        if not index:
            print("no point assigned to the cluster")
            centroid = [0,0] 
            new_centroid.append(centroid)
            continue
            
        point = [points[p] for p in index]
        print(point)
        centroid = np.mean(point, axis = 0)
        print(centroid)

        new_centroid.append(centroid)

    return new_centroid