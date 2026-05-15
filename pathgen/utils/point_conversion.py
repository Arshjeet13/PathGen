import numpy as np
from pyproj import Transformer


def gnss_to_xy(lat, lon, epsg):
    transformer = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True)
    x, y = transformer.transform(lon, lat)
    return np.array([x, y])
