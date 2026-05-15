import numpy as np


def find_nearest_node(point, points_array):
    # Competition supplies GPS (x, y) only — no z — so match on 2D distance.
    tx, ty = point[0], point[1]
    dists = (points_array[:, 0] - tx) ** 2 + (points_array[:, 1] - ty) ** 2
    return np.argmin(dists)
