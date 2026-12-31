from datetime import datetime
from pathlib import Path

#REPLACE WITH USER DEFINED VARIABLE
target_directory = Path("/home/michael/Pictures/wallpaper")


s_rank_dir = target_directory / "s_rank_wallpaper"



def wallpaper_repository_check(dir: str):
    dirpath = Path(home_path+dir)
    if dirpath.is_dir():
        print(f"Directory {dir} exists")
    else:
        print("No Directory")
        print(f"Making {dir}")
        dirpath.mkdir()


#wallpaper_repository_check()
#
#

class WP_Repository:
   def __init__(self, dir_path):
       home_path = str(Path.home())
       self.path = Path(home_path+dir_path)
       self.name = self.path.name
       self.contents = [] #populate using file_inventory()


"""
trashpath = Path("/home/michael/Pictures/Wallpaper/TRASH_wallpaper/")
def trash_folder_cleanup(trashpath):
    for items in trashpath.iterdir():
        if """
"""
def dircheck(dirs: tuple):
    for dir in dirs:
         wallpaper_repository_check(dir)

class Wallpaper_Dir():
    dirname =


class Trash_dir():
"""
