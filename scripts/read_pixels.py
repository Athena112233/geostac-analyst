from pystac_client import Client
import rasterio
from rasterio.enums import Resampling
import numpy as np

# define global constants
STAC_API_URL = "https://earth-search.aws.element84.com/v1"
COLLECTION_ID = "sentinel-2-l2a"
BBOX = [-117.322311,32.553759,-116.986542,32.879011] # bounding box for SD area
SEARCH_DATETIME = "2026-11-01/2026-11-30" # search for images in November 2026
DOWNSAMPLING_FACTOR = 10
SCL_CLASSES = {
    0: "No Data",
    1: "Saturated or defective",
    2: "Dark area pixels",
    3: "Cloud shadows",
    4: "Vegetation",
    5: "Not vegetated",
    6: "Water",
    7: "Unclassified",
    8: "Cloud medium probability",
    9: "Cloud high probability",
    10: "Thin cirrus",
    11: "Snow or ice",
}

# define helper functions
def search_scene(collections, bbox, search_datetime, cloud_coverage=10):

    # initialize a STAC client  
    client = Client.open(STAC_API_URL)

    # perform the search
    search = client.search(
        collections=collections,
        bbox=bbox,
        datetime=search_datetime,
        query={"eo:cloud_cover": {"lt": cloud_coverage}}
    )

    return search

def pick_lowest_cloud_item(items):
    """Get the layer with the minimum cloud cover from STAC items."""
    layer = min(items, key=lambda item: item.properties["eo:cloud_cover"])
    return layer

def get_layer_summary(dataset):
    """Compute layer summary: crs, resolution, width, height, dtype."""
    summary = {
        "crs": dataset.crs.to_epsg(),
        "resolution": dataset.res,
        "width": dataset.width,
        "height": dataset.height,
        "dtype": dataset.dtypes[0],
    }
    return summary

def get_layer_statistics(dataset):
    """Compute layer statistics: min, max, mean, std."""
    statistics = {
        "min": dataset.min(),
        "max": dataset.max(),
        "mean": dataset.mean(),
        "std": dataset.std(),
    }
    return statistics

def get_layer_percentages(dataset):
    """Compute the percentage of each unique value in the layer array."""
    # compress nodata
    valid_pixels = dataset.compressed() # this will extract unmasked value into a 1D array

    # compute valid data percentages
    unique, counts = np.unique(valid_pixels, return_counts=True)
    percentages = (counts / valid_pixels.size) * 100
    return zip(unique, percentages)

def main():
    """Main function to execute the script."""
    # search for asset
    search = search_scene(COLLECTION_ID, BBOX, SEARCH_DATETIME)
    items = search.item_collection()

    # get the item with the minimum cloud cover
    min_cloud_cover_item = pick_lowest_cloud_item(items)
    print(min_cloud_cover_item.id, min_cloud_cover_item.datetime, min_cloud_cover_item.properties["eo:cloud_cover"])
    print(min_cloud_cover_item.assets['red'].href)  # print the URL for the red band asset
    print(min_cloud_cover_item.assets['nir'].href)  # print the URL for the nir band asset
    print(min_cloud_cover_item.assets['scl'].href)  # print the URL for the scl band asset
    print('\n')

    # open red, nir, and scl with rasterio

    with rasterio.open(min_cloud_cover_item.assets['red'].href) as red:
        red_summary = get_layer_summary(red)
        print(f"Red layer summary: {red_summary}")

        new_width = red.width // DOWNSAMPLING_FACTOR
        new_height = red.height // DOWNSAMPLING_FACTOR
        red_resampled = red.read(
            out_shape = (red.count, new_height, new_width),
            resampling = Resampling.bilinear,
            masked = True
        )

        red_statistics = get_layer_statistics(red_resampled)
        print(f"Red layer statistics: {red_statistics}")
        print('\n')

    with rasterio.open(min_cloud_cover_item.assets['nir'].href) as nir:
        nir_summary = get_layer_summary(nir)
        print(f"NIR layer summary: {nir_summary}")

        new_width = nir.width // DOWNSAMPLING_FACTOR
        new_height = nir.height // DOWNSAMPLING_FACTOR
        nir_resampled = nir.read(
            out_shape = (nir.count, new_height, new_width),
            resampling = Resampling.bilinear,
            masked = True
        )

        nir_statistics = get_layer_statistics(nir_resampled)
        print(f"NIR layer statistics: {nir_statistics}")
        print('\n')

    with rasterio.open(min_cloud_cover_item.assets['scl'].href) as scl:
        scl_summary = get_layer_summary(scl)
        print(f"SCL layer summary: {scl_summary}")

        new_width = scl.width // DOWNSAMPLING_FACTOR
        new_height = scl.height // DOWNSAMPLING_FACTOR
        scl_resampled = scl.read(
            1, 
            out_shape = (new_height, new_width),
            resampling = Resampling.nearest,
            masked = True
        )

        scl_statistics = get_layer_statistics(scl_resampled)
        print(f"SCL layer statistics: {scl_statistics}")

        scl_percentages = get_layer_percentages(scl_resampled) # get percentage in zipped tuple
        for class_value, percentage in scl_percentages:
            class_name = SCL_CLASSES.get(class_value, "Unknown")
            print(f"SCL Class {class_value} ({class_name}): {percentage:.2f}%")


if __name__ == "__main__":
    main()