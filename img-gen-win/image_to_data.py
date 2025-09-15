import tomllib
import sys
from os import remove
from os.path import exists
from PIL import Image


# Video dimensions
HEIGHT = 360
WIDTH = 480
FUZZING_THRESHOLD = 0.1

# Sum the color of the pixels to add a softer check
# in case of ugly image compression issues
def check_pixel(pixel):
    return sum(pixel[i] for i in range(3)) < FUZZING_THRESHOLD * 255 * 3

# Make the output file a .txt instead of .bmp
def switch_extension(string):
    res = ''
    for i in range(len(string)-3):
        res += string[i]
    return res + "txt"

# Really annoying but necessary way to convert pixel data to vector data
# Basically find the first instance of a black enough pixel then record
# the last instance of a black enough pixel to create a vector between them
# Rinse and repeat for every y-layer of pixels and our data file is complete
def write_data(px, file):
    with open(file, "w") as output:
        first = True
        prev_x = 0
        prev_y = 0
        if check_pixel(px[0,0]):
            output.write("0,0\n")
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if check_pixel(px[x,y]):
                    if first:
                        if x == 0 and y == 0:
                            first = False
                        else:
                            output.write(f"{x},{y}\n")
                            first = False
                    if y != prev_y and not (prev_x == 0 and prev_y == 0):
                        output.write(f"{prev_x},{prev_y}\n")
                        output.write(f"{x},{y}\n")
                    elif x != (prev_x + 1) and not (prev_x == 0 and prev_y == 0):
                        output.write(f"{prev_x},{prev_y}\n")
                        if prev_x != x and not (x == 0 and y == 0):
                            output.write(f"{x},{y}\n")
                    prev_x = x
                    prev_y = y
        output.write(f"{prev_x},{prev_y}\n")

def pause():
    input("Press enter to continue...\n")

def getconfig():
    if not exists("settings.cfg"):
        print("No cfg file found, using default values.\n")
        return
    with open("settings.cfg", "rb") as f:
        cfg = tomllib.load(f)
        if "fuzzing" in cfg:
            if "threshold" in cfg["fuzzing"]:
                global FUZZING_THRESHOLD
                FUZZING_THRESHOLD = cfg["fuzzing"]["threshold"]
        if "image" in cfg:
            if "height" in cfg["image"]:
                global HEIGHT
                HEIGHT = cfg["image"]["height"]
            if "width" in cfg["image"]:
                global WIDTH
                WIDTH = cfg["image"]["width"]

def main():
    argv = sys.argv
    argc = len(argv)
    if argc > 1:
        getconfig()
        for i in range(1, argc):
            result = switch_extension(argv[i])
            if exists(result):
                q = input(f"File [{result}] already exists. Replace file? [y/N] ")
                if q.lower() == 'y':
                    remove(result)
                elif q == '' or q == 'n':
                    sys.exit("Skipping jobs\n")
                else:
                    sys.exit("Unrecognized option, aborting\n")
            with Image.open(argv[i]) as im:
                px = im.load()
                write_data(px, result)
    else:
        print(f"Usage: {argv[0]} <input[]>")

    pause()

if __name__ == "__main__":
    main()
