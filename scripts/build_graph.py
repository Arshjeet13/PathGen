"""Build the navigable graph from a LiDAR point cloud.

Saves nodes.npy, edges.npy, and meta.json (containing source EPSG) into artifacts/.
"""
import sys
import json
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import laspy

from pathgen.config import ARTIFACTS_DIR, NODES_PATH, EDGES_PATH, META_PATH
from pathgen.pointcloud.load_clean import load_and_clean_lidar
from pathgen.pointcloud.knn_builder import build_knn
from pathgen.pathplanning.graph_builder import build_graph_vectorized


def main():
    laz_path = input("Enter LAZ file path: ").strip()

    t0 = time.perf_counter()
    points = load_and_clean_lidar(laz_path)
    with laspy.open(laz_path) as laz:
        epsg = laz.header.parse_crs().to_epsg()
    print(f"Load + clean : {time.perf_counter() - t0:.2f}s  ({len(points)} points)")

    t0 = time.perf_counter()
    neighbour_indices, neighbour_distances = build_knn(points)
    print(f"KNN          : {time.perf_counter() - t0:.2f}s")

    t0 = time.perf_counter()
    edges = build_graph_vectorized(points, neighbour_indices, neighbour_distances)
    print(f"Graph build  : {time.perf_counter() - t0:.2f}s  ({len(edges)} edges)")

    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    np.save(NODES_PATH, points)
    np.save(EDGES_PATH, edges)
    with open(META_PATH, "w") as f:
        json.dump({"epsg": epsg, "source_laz": laz_path}, f, indent=2)

    print(f"Saved {len(points)} nodes  -> {NODES_PATH}")
    print(f"Saved {len(edges)} edges   -> {EDGES_PATH}")
    print(f"Saved metadata (EPSG={epsg}) -> {META_PATH}")


if __name__ == "__main__":
    main()
