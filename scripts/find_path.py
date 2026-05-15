"""Prompt for start/target GPS coordinates, run A* over the built graph, save the path."""
import sys
import json
import pickle
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from pathgen.config import (
    NODES_PATH,
    EDGES_PATH,
    PATH_PATH,
    NEAREST_NODES_PATH,
    META_PATH,
    Z_SCALE,
)
from pathgen.utils.point_conversion import gnss_to_xy
from pathgen.utils.nearest_point import find_nearest_node
from pathgen.pathplanning.a_star import a_star, build_graph_from_edges


def _read_gps(prompt):
    lat, lon = map(float, input(prompt).split())
    return lat, lon


def main():
    with open(META_PATH) as f:
        meta = json.load(f)
    epsg = meta["epsg"]

    t0 = time.perf_counter()
    nodes = np.load(NODES_PATH)
    edges = np.load(EDGES_PATH)
    print(f"Load artifacts : {time.perf_counter() - t0:.2f}s  ({len(nodes)} nodes, {len(edges)} edges)")

    lat, lon = _read_gps("Enter GPS of start point (lat lon): ")
    sx, sy = gnss_to_xy(lat, lon, epsg)
    start_idx = int(find_nearest_node([sx, sy], nodes))

    num_targets = int(input("Enter number of targets: "))
    nearest_nodes = [num_targets, [start_idx, nodes[start_idx].tolist()]]
    target_indices = []
    for i in range(num_targets):
        lat, lon = _read_gps(f"Enter GPS of target {i + 1} (lat lon): ")
        tx, ty = gnss_to_xy(lat, lon, epsg)
        idx = int(find_nearest_node([tx, ty], nodes))
        target_indices.append(idx)
        nearest_nodes.append([idx, nodes[idx].tolist()])

    with open(NEAREST_NODES_PATH, "wb") as f:
        pickle.dump(nearest_nodes, f)

    t0 = time.perf_counter()
    graph = build_graph_from_edges(edges, len(nodes))
    print(f"Build graph    : {time.perf_counter() - t0:.2f}s")

    pairs = []
    if target_indices:
        pairs.append((start_idx, target_indices[0]))
        for i in range(len(target_indices) - 1):
            pairs.append((target_indices[i], target_indices[i + 1]))

    t0 = time.perf_counter()
    path = [a_star(graph, nodes, s, t, z_scale=Z_SCALE) for s, t in pairs]
    print(f"A*             : {time.perf_counter() - t0:.2f}s  ({len(path)} segments)")

    path_array = np.array([list(segment) for segment in path], dtype=object)
    np.save(PATH_PATH, path_array)
    print(f"Saved path ({len(path)} segments) -> {PATH_PATH}")


if __name__ == "__main__":
    main()
