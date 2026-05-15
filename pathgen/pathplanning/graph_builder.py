import numpy as np

from ..utils.geo_helpers import compute_edge_weight_vectorized


def build_graph_vectorized(points, neighbour_indices, neighbour_distances):
    """Return edges as an (M, 3) array of [src, dst, weight] — directed, one row per direction."""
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

    return np.stack([i_indices, j_indices, edge_weights], axis=1)
