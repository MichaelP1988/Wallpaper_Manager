from pathlib import Path

#from constants.constants import VALID_FILE_EXTENSIONS  - Fix this later.
#
valid_file_extensions = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".tif", ".heic", ".heif", ".avif")

# use this:    https://www.w3schools.com/python/ref_string_endswith.asp
# maybe not.  Try using any() instead.
# Are you sure?  Could looping through valid file extensions and using endswith be more efficient?
# Python's in already checks for substrings.  I think there's a good argument for either one.

test_path = Path("/home/michael/Pictures/Wallpaper/Unsorted_wallpaper/")

#Ouput is a little wonky.  Subdirectories print their output seperately.  Need a way to combine all iterations of a run into one output.
def file_inventory(directory):
    valid_files = []
    invalid_files = []
    for file in directory.iterdir():
        if file.is_dir():
            file_inventory(file)
        else:
            if any(extension in str(file) for extension in valid_file_extensions):
                valid_files.append(file)
            else:
                invalid_files.append(file)

    print(f"VALID FILES: {valid_files}")
    print(f"INVALID FILES: {invalid_files}")

file_inventory(test_path)
