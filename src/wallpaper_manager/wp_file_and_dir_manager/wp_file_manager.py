from pathlib import Path

#from constants.constants import VALID_FILE_EXTENSIONS  - Fix this later.
#
valid_file_extensions = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".tif", ".heic", ".heif", ".avif")

# use this:    https://www.w3schools.com/python/ref_string_endswith.asp
# maybe not.  Try using any() instead.
# Are you sure?  Could looping through valid file extensions and using endswith be more efficient?
# Python's in already checks for substrings.  I think there's a good argument for either one.



def file_inventory(directory: Path) -> list:
    valid_files = []

    for extension in valid_file_extensions:
        for file in directory.rglob(f"*{extension}"):
            valid_files.append(file)

#ENABLE NEXT TWO PRINT LINES FOR TESTING
    #print(f"NUMBER of IMAGES FOUND: {len(valid_files)}\n")
    #print(f"LIST of VALID FILES: {valid_files}\n")

    return valid_files

#NEXT TWO LINES FOR TESTING PURPOSES ONLY
#test_path = Path("/home/michael/Pictures/Wallpaper/Unsorted_wallpaper/")
#file_inventory(test_path)
