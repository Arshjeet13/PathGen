# Loads a LiDAR .laz file and downsamples it to at most 5 spatially spread points per
# 1m² grid cell, preserving terrain shape while reducing point count for graph building.

import numpy as np
import laspy

from ..config import CELL_SIZE

# Normalized target positions within each cell (0–1). One point is kept near each.
_TARGETS = np.array([
    [0.50, 0.50],
    [0.25, 0.25],
    [0.75, 0.25],
    [0.25, 0.75],
    [0.75, 0.75],
])


def load_and_clean_lidar(path, cell_size=CELL_SIZE):
    laz = laspy.read(path)
    all_points = np.vstack((np.asarray(laz.x), np.asarray(laz.y), np.asarray(laz.z))).T

    xy = all_points[:, :2]
    xy_min = xy.min(axis=0)
    shifted = xy - xy_min

    cell_idx = np.floor(shifted / cell_size).astype(int)

    # Encode 2D cell index as a single integer for numpy-based grouping.
    # cy is in [0, width-1] so cx*width+cy is unique for every (cx, cy) pair.
    width = cell_idx[:, 1].max() + 1
    cell_flat = cell_idx[:, 0] * width + cell_idx[:, 1]
    sort_order = np.argsort(cell_flat, kind='stable')
    sorted_cells = cell_flat[sort_order]
    boundaries = np.flatnonzero(np.diff(sorted_cells)) + 1
    groups = np.split(sort_order, boundaries)

    kept_indices = []

    for inds in groups:
        if len(inds) < len(_TARGETS):
            kept_indices.extend(inds)
            continue

        cx, cy = cell_idx[inds[0]]
        pts = all_points[inds]
        cell_origin = xy_min + np.array([cx, cy]) * cell_size
        local_xy = (pts[:, :2] - cell_origin) / cell_size

        available = np.ones(len(inds), dtype=bool)
        for t in _TARGETS:
            d2 = np.sum((local_xy - t) ** 2, axis=1)
            d2[~available] = np.inf
            idx = np.argmin(d2)
            kept_indices.append(inds[idx])
            available[idx] = False

    return all_points[np.array(kept_indices)]
