#from wp_file_manager import wallpaper_repository_manager
import wp_file_manager

#Replace witih user defined directories
directories = ["/home/michael/Pictures/wallpaper", "/home/michael/Pictures/Wallpaper/S_rank_wallpaper", "/home/michael/Pictures/Wallpaper/A_rank_wallpaper", "/home/michael/Pictures/Wallpaper/B_rank_wallpaper", "/home/michael/Pictures/Wallpaper/C_rank_wallpaper", "/home/michael/Pictures/Wallpaper/TRASH_wallpaper"]


def dircheck(dirs):
    for dir in dirs:
         wp_file_manager.wallpaper_repository_manager(dir)

dircheck(directories)
