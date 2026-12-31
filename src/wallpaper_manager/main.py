#import wp_file_and_dir_manager.wp_directory_manager
#import wp_file_and_dir_manager.wp_file_manager

from wp_constants_and_settings.constants import (
    DEFAULT_DIRECTORIES,
    VALID_FILE_EXTENSIONS,
)
from wp_file_and_dir_manager.wp_directory_manager import WP_Repository
from wp_file_and_dir_manager.wp_file_manager import file_inventory

#starting with making main repository folder.
#print(f"({wp_file_and_dir_manager.WP_Repository(DEFAULT_DIRECTORIES["parent"].name)}")
#
main_repository = WP_Repository(DEFAULT_DIRECTORIES["parent"])
print(f"PARENT_REPOSITORY: {main_repository.name}")
print(f"PATH: {main_repository.path}")




"""
#wp_file_and_dir_manager.wp_directory_manager.dircheck(DEFAULT_DIRECTORIES)

#test_path = "/home/michael/Pictures/Wallpaper/Unsorted_wallpaper/"

#wp_file_and_dir_manager.wp_file_manager.file_inventory(test_path, VALID_FILE_EXTENSIONS)
"""
