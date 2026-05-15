import math

import folium


def _webmerc_to_latlon(x, y):
    lon = x / 6378137 * (180 / math.pi)
    lat = math.degrees(2 * math.atan(math.exp(y / 6378137)) - math.pi / 2)
    return lat, lon


def _node_to_latlon(node_idx, nodes):
    x, y, _ = nodes[node_idx]
    return _webmerc_to_latlon(x, y)


def render_path(nodes, path_array, start_node_idx, target_node_indices, output_path):
    path_coords = []
    for segment in path_array:
        for node_idx in segment:
            path_coords.append(_node_to_latlon(node_idx, nodes))

    m = folium.Map(location=path_coords[0], zoom_start=17, tiles="Esri.WorldImagery")
    folium.PolyLine(path_coords, color="red", weight=3, opacity=0.9).add_to(m)

    start_lat, start_lon = _node_to_latlon(start_node_idx, nodes)
    folium.CircleMarker(
        (start_lat, start_lon),
        radius=7, color="white", fill=True,
        fill_color="lime", fill_opacity=1,
        tooltip="Start",
    ).add_to(m)

    for i, idx in enumerate(target_node_indices):
        lat, lon = _node_to_latlon(idx, nodes)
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
