import urlpath

from .rasterio import RasterioDriver
from .raw import RawDriver
from .textfiles import TextfilesDriver


drivers = {
    'rasterio': RasterioDriver,
    'raw': RawDriver,
    'textfiles': TextfilesDriver,
}


suffix2driver = {
    '.tif': 'rasterio',
    '.jp2': 'rasterio',
    '.xml': 'textfiles',
}


def get_driver(uri, driver=None):
    """
    Find and initialize driver for an asset

    :param uri: (string) URI to the asset
    :param driver: (optional, string) name of the required driver
    """
    if driver is None:
        # Parse the URI to get the file extension
        path = urlpath.URL(uri)
        suffix = path.suffix.lower()
        
        # Look up the driver based on the file extension
        driver = suffix2driver.get(suffix)
        
        if driver is None:
            raise ValueError(f"No driver found for file extension: {suffix}")
    
    # Get the driver class from the drivers dictionary
    driver_class = drivers.get(driver)
    
    if driver_class is None:
        raise ValueError(f"Unknown driver: {driver}")
    
    # Return an initialized instance of the driver
    return driver_class()
