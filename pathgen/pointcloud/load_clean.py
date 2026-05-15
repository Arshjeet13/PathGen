import numpy as np
from collections import defaultdict
import laspy

from ..config import CELL_SIZE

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

    cells = defaultdict(list)
    for i, (cx, cy) in enumerate(cell_idx):
        cells[(cx, cy)].append(i)

    kept_indices = []

    for (cx, cy), inds in cells.items():
        inds = np.array(inds)

        if len(inds) < len(_TARGETS):
            kept_indices.extend(inds)
            continue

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

    kept_indices = np.array(kept_indices)
    kept_indices = kept_indices[np.argsort(kept_indices)]
    return all_points[kept_indices]
