from pathlib import Path

#from wallpaper_manager.wp_constant_and_settings.constants import VALID_FILE_EXTENSIONS

#from constants.constants import VALID_FILE_EXTENSIONS  - Fix this later.
#
#valid_file_extensions = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".tif", ".heic", ".heif", ".avif")

# use this:    https://www.w3schools.com/python/ref_string_endswith.asp
# maybe not.  Try using any() instead.
# Are you sure?  Could looping through valid file extensions and using endswith be more efficient?
# Python's in already checks for substrings.  I think there's a good argument for either one.
# The answer is neither.  rglob has a built-in filter.


def file_inventory(directory: str, extensions:tuple) -> list:
    valid_files = []


    for extension in extensions:
        for file in Path(directory).rglob(f"*{extension}"):
            valid_files.append(file)

#ENABLE NEXT TWO PRINT LINES FOR TESTING
    #print(f"NUMBER of IMAGES FOUND: {len(valid_files)}\n")
    #print(f"LIST of VALID FILES: {valid_files}\n")

    return valid_files

#file_inventory(test_path)
