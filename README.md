# PathGen

Autonomous path generation for the Wisconsin Robotics rover. Takes a LiDAR scan of terrain as input and finds a traversable path between GPS waypoints, avoiding slopes too steep for the rover.


## Setup

Install dependencies:

```bash
pip install numpy scipy laspy[lazrs] pyproj rustworkx folium
```

## Usage

**Step 1 — build the graph (once per dataset):**

```bash
python scripts/build_graph.py
# Enter LAZ file path: data/MDRS-region/lidar-data/mdrs.laz
```

**Step 2 — find a path:**

```bash
python scripts/find_path.py
# Enter GPS of start point (lat lon): 38.4063 -110.7918
# Enter number of targets: 1
# Enter GPS of target 1 (lat lon): 38.406287 -110.788432
```

**Step 3 — visualize:**

```bash
python scripts/visualize.py
# Open artifacts/path_output.html in a browser
```

## Configuration

All parameters are in `pathgen/config.py`:

| Parameter | Default | Description |
|---|---|---|
| `CELL_SIZE` | `1.0` m | Grid cell size for point cloud downsampling |
| `K_NEIGHBORS` | `10` | Number of nearest neighbors per node in the graph |
| `MAX_SLOPE_DEG` | `36°` | Maximum traversable slope — steeper edges are dropped |
| `SLOPE_MULTIPLIER` | `5` | How much uphill slope inflates edge cost |
| `Z_SCALE` | `1.0` | Weight of elevation difference in the A* heuristic |

## Repository layout

```
scripts/        — runnable pipeline scripts
pathgen/
  config.py         — all parameters and file paths
  pointcloud/       — LiDAR loading and downsampling
  pathplanning/     — graph construction and A*
  utils/            — coordinate conversion, nearest-node lookup
  viz/              — HTML map rendering
data/           — LiDAR datasets (.laz files)
artifacts/      — output files (generated at runtime)
```

## How it works

The pipeline has three stages:

**1. Build graph** (`scripts/build_graph.py`)

Reads a `.laz` LiDAR point cloud and constructs a navigable graph of the terrain.

- Downsamples the point cloud to at most 5 spatially spread points per 1m² cell, preserving terrain shape while reducing point count
- Builds a K-nearest-neighbor graph (k=10) over the remaining points using a KD-tree, where nearness is defined by euclidean distance
- Computes a directed edge weight for each neighbor pair: `weight = distance × (1 + slope_cost)`, where uphill edges are penalized more than downhill
- Drops any edge whose absolute slope exceeds 36° (too steep for the rover)
- Saves `nodes.npy`, `edges.npy`, and `meta.json` to `artifacts/`

This step is slow and only needs to be run once per LiDAR dataset. So, this should be run before the competition begins.
(a dataset with ~18 million points is processed in ~2 minutes)

**2. Find path** (`scripts/find_path.py`)

Loads the prebuilt graph and runs A* between GPS waypoints.

- Accepts a start point and one or more target waypoints as GPS coordinates (lat/lon)
- Converts coordinates from WGS84 to the projected CRS of the LiDAR data using the EPSG code stored in `meta.json`
- Finds the nearest graph node to each waypoint using 2D Euclidean distance (no z, since competition GPS has no elevation)
- Runs A* across each consecutive pair of waypoints using the `rustworkx` graph library
- Saves the resulting path to `artifacts/path.npy`

This step is fast and can be re-run with different waypoints without rebuilding the graph.

**3. Visualize** (`scripts/visualize.py`)

Renders the path as an interactive HTML map overlaid on Esri satellite imagery using `folium`. Open `artifacts/path_output.html` in a browser to view it.
