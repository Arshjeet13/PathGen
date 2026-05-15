import numpy as np

from ..utils.geo_helpers import compute_edge_weight_vectorized


def build_graph_vectorized(points, neighbour_indices, neighbour_distances):
    """Return edges as an (M, 3) array of [a, b, weight] with a < b, slope-filtered."""
    N = points.shape[0]
    k = neighbour_indices.shape[1]

    i_indices = np.repeat(np.arange(N), k)
    j_indices = neighbour_indices.flatten()
    dists = neighbour_distances.flatten()

    edge_weights = compute_edge_weight_vectorized(i_indices, j_indices, dists, points)

    mask = ~np.isinf(edge_weights)
    i_indices = i_indices[mask]
    j_indices = j_indices[mask]
    edge_weights = edge_weights[mask]

    a = np.minimum(i_indices, j_indices)
    b = np.maximum(i_indices, j_indices)
    _, unique_idx = np.unique(np.stack([a, b], axis=1), axis=0, return_index=True)

    return np.stack([a[unique_idx], b[unique_idx], edge_weights[unique_idx]], axis=1)
