from wp_constants_and_settings.constants import (
    DEFAULT_DIRECTORIES,
    VALID_FILE_EXTENSIONS,
)
from wp_file_and_dir_manager.wp_directory_manager import wallpaper_repository_check
from wp_file_and_dir_manager.wp_file_manager import file_inventory


def dircheck(dirs: tuple):
    for dir in dirs:
         wallpaper_repository_check(dir)

dircheck(DEFAULT_DIRECTORIES)


test_path = "/home/michael/Downloads/"
#"/home/michael/Pictures/Wallpaper/Unsorted_wallpaper/"

file_inventory(test_path, VALID_FILE_EXTENSIONS)
