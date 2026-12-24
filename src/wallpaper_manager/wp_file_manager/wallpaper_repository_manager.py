import os
from pathlib import Path

#REPLACE WITH USER DEFINED VARIABLE
target_directory = Path("/home/michael/Pictures/wallpaper")


s_rank_dir = target_directory / "s_rank_wallpaper"

home_path = str(Path.home())

def wallpaper_repository_check(dir: str):
    dirpath = Path(home_path+dir)
    if dirpath.is_dir():
        print(f"Directory {dir} exists")
    else:
        print("No Directory")
        print(f"Making {dir}")
        dirpath.mkdir()


#wallpaper_repository_check()
