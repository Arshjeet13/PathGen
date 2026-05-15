from pathlib import Path

# Graph build / A* parameters
K_NEIGHBORS = 10
MAX_SLOPE_DEG = 36
SLOPE_MULTIPLIER = 5
CELL_SIZE = 1.0
Z_SCALE = 1.0

# Repo layout
REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
ARTIFACTS_DIR = REPO_ROOT / "artifacts"

# Artifact paths
NODES_PATH = ARTIFACTS_DIR / "nodes.npy"
EDGES_PATH = ARTIFACTS_DIR / "edges.npy"
PATH_PATH = ARTIFACTS_DIR / "path.npy"
NEAREST_NODES_PATH = ARTIFACTS_DIR / "nearest_nodes.pkl"
VISUALIZATION_PATH = ARTIFACTS_DIR / "path_output.html"
META_PATH = ARTIFACTS_DIR / "meta.json"

# Rover reference (not consumed by code; kept for project notes)
# Wheel width: 8 in   Wheel diameter: 8.5 in
# Ground Clearance w/ arm: 8.5 in   Ground clearance w/o arm: 13 in
# Rover width: 31 in  Rover length: 39 in
# MDRS test waypoints:
#   start:   38.4063   -110.7918   1332
#   target1: 38.406287 -110.788432 1332
