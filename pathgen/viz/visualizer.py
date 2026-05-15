import csv

import folium
from pyproj import Transformer


def _node_to_latlon(node_idx, nodes, transformer):
    x, y, _ = nodes[node_idx]
    lon, lat = transformer.transform(x, y)
    return lat, lon


def save_path_csv(path_coords, csv_path):
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["lat", "lon"])
        writer.writerows(path_coords)


def render_path(nodes, path_array, start_node_idx, target_node_indices, output_path, epsg, csv_path=None):
    transformer = Transformer.from_crs(f"EPSG:{epsg}", "EPSG:4326", always_xy=True)

    path_coords = []
    for segment in path_array:
        for node_idx in segment:
            path_coords.append(_node_to_latlon(node_idx, nodes, transformer))

    m = folium.Map(location=path_coords[0], zoom_start=17, tiles="Esri.WorldImagery")
    folium.PolyLine(path_coords, color="red", weight=3, opacity=0.9).add_to(m)

    start_lat, start_lon = _node_to_latlon(start_node_idx, nodes, transformer)
    folium.CircleMarker(
        (start_lat, start_lon),
        radius=7, color="white", fill=True,
        fill_color="lime", fill_opacity=1,
        tooltip="Start",
    ).add_to(m)

    for i, idx in enumerate(target_node_indices):
        lat, lon = _node_to_latlon(idx, nodes, transformer)
        folium.CircleMarker(
            (lat, lon),
            radius=7, color="white", fill=True,
            fill_color="orange", fill_opacity=1,
            tooltip=f"Target {i + 1}",
        ).add_to(m)

    folium.CircleMarker(
        path_coords[-1],
        radius=7, color="white", fill=True,
        fill_color="red", fill_opacity=1,
        tooltip="End",
    ).add_to(m)

    m.save(str(output_path))

    if csv_path is not None:
        save_path_csv(path_coords, csv_path)
