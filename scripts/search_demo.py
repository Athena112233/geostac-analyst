from pystac_client import Client

# initialize a STAC client for the Sentinel-2 L2A collection
client = Client.open("https://earth-search.aws.element84.com/v1")

# https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a
# define search parameters
collections=["sentinel-2-l2a"]
bbox = [-117.322311,32.553759,-116.986542,32.879011] # bounding box for SD area
search_datetime = "2026-11-01/2026-11-30" # search for images in November 2026
cloud_cover = 10 # maximum cloud coverage percentage

# perform the search
search = client.search(
    collections=collections,
    bbox=bbox,
    datetime=search_datetime,
    query={"eo:cloud_cover": {"lt": cloud_cover}}
)

items = search.item_collection()
for item in items:
    print(item.id, item.datetime, item.properties["eo:cloud_cover"])
