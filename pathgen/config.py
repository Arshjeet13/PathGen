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
PATH_CSV_PATH = ARTIFACTS_DIR / "path_latlon.csv"
META_PATH = ARTIFACTS_DIR / "meta.json"

# Rover reference (not consumed by code; kept for project notes)
# Wheel width: 8 in   Wheel diameter: 8.5 in
# Ground Clearance w/ arm: 8.5 in   Ground clearance w/o arm: 13 in
# Rover width: 31 in  Rover length: 39 in
