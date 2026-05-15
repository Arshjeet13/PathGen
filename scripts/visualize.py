"""Render the saved path as an interactive HTML map."""
import sys
import json
import pickle
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from pathgen.config import (
    NODES_PATH,
    PATH_PATH,
    NEAREST_NODES_PATH,
    VISUALIZATION_PATH,
    META_PATH,
    PATH_CSV_PATH,
)
from pathgen.viz.visualizer import render_path


def main():
    with open(META_PATH) as f:
        meta = json.load(f)
    epsg = meta["epsg"]

    nodes = np.load(NODES_PATH)
    path_array = np.load(PATH_PATH, allow_pickle=True)
    with open(NEAREST_NODES_PATH, "rb") as f:
        nearest_nodes = pickle.load(f)

    start_idx = nearest_nodes[1][0]
    target_indices = [entry[0] for entry in nearest_nodes[2:]]

    render_path(nodes, path_array, start_idx, target_indices, VISUALIZATION_PATH, epsg, PATH_CSV_PATH)
    print(f"Wrote {VISUALIZATION_PATH}. Open it in a browser.")
    print(f"Wrote {PATH_CSV_PATH}")


if __name__ == "__main__":
    main()
