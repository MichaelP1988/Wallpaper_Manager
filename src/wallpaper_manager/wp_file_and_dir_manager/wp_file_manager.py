from pathlib import Path

#from constants.constants import VALID_FILE_EXTENSIONS  - Fix this later.
#
valid_file_extensions = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".tif", ".heic", ".heif", ".avif")

# use this:    https://www.w3schools.com/python/ref_string_endswith.asp
# maybe not.  Try using any() instead.
# Are you sure?  Could looping through valid file extensions and using endswith be more efficient?
# Python's in already checks for substrings.  I think there's a good argument for either one.


test_path = Path("/home/michael/Pictures/Wallpaper/Unsorted_wallpaper/") #for testing purposes only.

#Ouput is a little wonky.  Subdirectories print their output seperately.  Need a way to combine all iterations of a run into one output.
def file_inventory(directory):
    valid_files = []
    for file in directory.iterdir():
        if file.is_dir():
            file_inventory(file)
        else:
            if any(extension in str(file) for extension in valid_file_extensions):
                valid_files.append(file)

    print(f"MAIN VALID FILES: {valid_files}\n")
    return valid_files



#Version 2 that I'm working on.
"""
def file_inventory(directory):
    valid_files = []
    dirs = []
    for folder in directory.iterdir():
        if folder.is_dir():
            dirs.append(folder)


    for dir in dirs:
        for file in Path(str(dir)).iterdir():
            if any(extension in str(file) for extension in valid_file_extensions):
                valid_files.append(file)

    print(f"MAIN VALID FILES: {valid_files}\n")
    return valid_files
"""



#file_inventory(test_path)



def file_inventory_wrapper(directory):
    wrapper_valid_files = []

    #wrapper_valid_files.extend(file_inventory(directory))
    for result in file_inventory(directory):
        wrapper_valid_files.append(result)

    print(f"WRAPPER VALID FILES: {wrapper_valid_files}")


file_inventory_wrapper(test_path)
