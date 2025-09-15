# Preplanning Images
Copy the `Preplanning Images` folder to your `mods/` folder to install the mod.

## Adding custom images
Either download the `img-gen-win` zip from [releases](https://github.com/rockymoto517/preplan-images/releases) or build it from source.

1. Convert your image to jpg if required.
2. Drag and drop it onto the executable.
    * Use it from the cli if you're familiar
3. Move the outputted txt file into `data` folder inside `Preplanning Images`.

Note: It will likely take several iterations of messing with the `settings.cfg` file to get the drawing to come out correctly!

## Building
Depends on [uv](https://github.com/astral-sh/uv).

Simply run
```
$ uv lock
...
$ uv sync
...
$ uv run pyinstaller -F image_to_data.py
```
