# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "contextily",
#     "geopandas",
#     "gpxpy",
#     "matplotlib",
#     "shapely",
# ]
# ///

import gpxpy
import geopandas as gpd
from shapely.geometry import LineString
import matplotlib.pyplot as plt
import contextily as cx

def plot_gpx_trajectory(gpx_path, out_transparent='trajectory_transparent.png', out_basemap='trajectory_basemap.png'):
    # 1. Parse the GPX file
    with open(gpx_path, 'r') as gpx_file:
        gpx = gpxpy.parse(gpx_file)

    # Extract longitudes and latitudes
    points = []
    for track in gpx.tracks:
        for segment in track.segments:
            for point in segment.points:
                points.append((point.longitude, point.latitude))

    if not points:
        raise ValueError("No track points found in the provided GPX file.")

    # 2. Convert points to a GeoDataFrame
    line = LineString(points)
    gdf = gpd.GeoDataFrame({'geometry': [line]}, crs="EPSG:4326")

    # ==========================================
    # STEP 1: Plot WITHOUT basemap (Transparent)
    # ==========================================
    fig, ax = plt.subplots(figsize=(10, 10))
    gdf.plot(ax=ax, color='blue', linewidth=3)
    ax.set_axis_off()

    plt.savefig(out_transparent, transparent=True, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"Saved transparent trajectory to: {out_transparent}")

    # ==========================================
    # STEP 2: Plot WITH basemap
    # ==========================================
    gdf_wm = gdf.to_crs(epsg=3857)

    fig, ax = plt.subplots(figsize=(10, 10))
    gdf_wm.plot(ax=ax, color='red', linewidth=3)

    cx.add_basemap(ax, source=cx.providers.OpenStreetMap.Mapnik)
    ax.set_axis_off()

    plt.savefig(out_basemap, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"Saved trajectory with basemap to: {out_basemap}")

# Replace 'your_route.gpx' with your actual file name
if __name__ == "__main__":
    plot_gpx_trajectory('data/Muenster_Bahnhof_Muenster.gpx')
