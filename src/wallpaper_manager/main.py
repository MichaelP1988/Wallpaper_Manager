from wp_file_and_dir_manager.wp_directory_manager import wallpaper_repository_check

from wp_constants.constants import DEFAULT_DIRECTORIES


def dircheck(dirs: list):
    for dir in dirs:
         wallpaper_repository_check(dir)

dircheck(DEFAULT_DIRECTORIES)
