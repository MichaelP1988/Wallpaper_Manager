from wp_file_manager.wallpaper_repository_manager import wallpaper_repository_check

#Default location to be replaced with user defined directories
directories = ["/Pictures/Wallpaper", "/Pictures/Wallpaper/A_rank_wallpaper", "/Pictures/Wallpaper/B_rank_wallpaper", "/Pictures/Wallpaper/C_rank_wallpaper", "/Pictures/Wallpaper/D_rank_wallpaper", "/Pictures/Wallpaper/TRASH_wallpaper"]


def dircheck(dirs: list):
    for dir in dirs:
         wallpaper_repository_check(dir)

dircheck(directories)
