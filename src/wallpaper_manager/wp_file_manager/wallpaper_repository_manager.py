import os
from pathlib import Path

#REPLACE WITH USER DEFINED VARIABLE
target_directory = Path("/home/michael/Pictures/wallpaper")


s_rank_dir = target_directory / "s_rank_wallpaper"



def wallpaper_repository_check(dir: Path):
    if dir.is_dir():
        print("Directory exists")
    else:
        print("No Directory")
        print(f"Making {dir}")
        dir.mkdir()


#wallpaper_repository_check()
