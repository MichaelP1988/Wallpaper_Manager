#Default location if the user has not defined a target location.
DEFAULT_DIRECTORIES = {
"parent": ("/Pictures/Wallpaper"),
"ranked": ("/Pictures/Wallpaper/A_rank_wallpaper", "/Pictures/Wallpaper/B_rank_wallpaper",
    "/Pictures/Wallpaper/C_rank_wallpaper", "/Pictures/Wallpaper/D_rank_wallpaper", "/Pictures/Wallpaper/Unsorted_wallpaper"),
"seasonal": ("/Pictures/Wallpaper/Christmas_wallpaper", "/Pictures/Wallpaper/Easter_wallpaper",
    "/Pictures/Wallpaper/Halloween_wallpaper"),
"trash": ("/Pictures/Wallpaper/TRASH_wallpaper")
}

#Valid file extensions.  All other file types are ignored.
VALID_FILE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff", ".tif", ".heic", ".heif", ".avif")
