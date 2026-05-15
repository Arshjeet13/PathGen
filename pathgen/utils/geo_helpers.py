import numpy as np

from ..config import MAX_SLOPE_DEG, SLOPE_MULTIPLIER


def compute_edge_weight_vectorized(i_indices, j_indices, dists, points):
    dx = points[j_indices, 0] - points[i_indices, 0]
    dy = points[j_indices, 1] - points[i_indices, 1]
    dz = points[j_indices, 2] - points[i_indices, 2]

    horizontal_dists = np.sqrt(dx ** 2 + dy ** 2)
    horizontal_dists = np.maximum(horizontal_dists, 1e-6)

    slope_degrees = np.degrees(np.arctan(np.abs(dz) / horizontal_dists))
    mask = slope_degrees <= MAX_SLOPE_DEG

    signed_slope = np.degrees(np.arctan(dz / horizontal_dists))
    slope_costs = np.clip((signed_slope / MAX_SLOPE_DEG) * SLOPE_MULTIPLIER, 0, SLOPE_MULTIPLIER)
    edge_weight = dists * (1 + slope_costs)
    edge_weight[~mask] = np.inf

    return edge_weight
