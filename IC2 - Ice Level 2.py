import icepyx as ipx
import os
import matplotlib.pyplot as plt
import h5py
import glob
import numpy as np

# Set the path to store downloaded data
download_path = os.path.join(os.getcwd(), "data")
os.makedirs(download_path, exist_ok=True)

# Define search parameters
short_name = 'ATL06'
spatial_extent = [-49.5, 67.0, -48.5, 68.0]  # Western Greenland
date_range = ['2019-06-01', '2019-06-10']    

# Create an icepyx Query object (v2.x)
region = ipx.Query(
    product=short_name,
    spatial_extent=spatial_extent,
    date_range=date_range
)

# Search for granules
granules = region.avail_granules()
print("Number of granules found:", len(granules))

if len(granules) == 0:
    print("No granules found for the given parameters.")
else:
    # Order granules (optional in v2.x, can be skipped for direct download)
    region.order_granules(granules)
    # Download granules directly from the region object
    region.download_granules(path=download_path)

    # Find downloaded ATL06 granule files
    granule_files = glob.glob(os.path.join(download_path, "*.h5"))

    if len(granule_files) == 0:
        print("No granule files found in the download directory.")
    else:
        with h5py.File(granule_files[0], 'r') as f:
            group = 'gt2l'
            try:
                lat = f[f'{group}/land_ice_segments/latitude'][:]
                h_li = f[f'{group}/land_ice_segments/h_li'][:]
                mask = np.isfinite(h_li)
                lat = lat[mask]
                h_li = h_li[mask]
                plt.figure(figsize=(10, 6))
                plt.scatter(lat, h_li, s=1, alpha=0.5)
                plt.xlabel('Latitude (Degrees)')
                plt.ylabel('Height (Meters)')
                plt.title(f'ATL06 Segment Heights for {group}')
                plt.grid(True)
                plt.show()
            except KeyError:
                print(f"Could not find 'h_li' or 'latitude' in group '{group}' in the granule.")