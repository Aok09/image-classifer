import os, json

IMageFormats = [
    "JPG", "jpeg", "jpe", "jfif", "jfi",
    "PNG",
    "RAW", "arw", "cr2", "nrw", "k25",
    "BMP", "dip",
    "JPEG", "jp2", "j2k", "jpf", "jpm", "mj2",
    "SVG", "svgz"
]

ImgagesFound = []

def OpenJs():
    with open("JsonDump\\files.json", "r") as files:
        files = json.load(files)
    return files

files = OpenJs()
for i in files:
    try:
        if i.split(".")[(len(i.split(".")))-1] in IMageFormats:
            ImgagesFound.append(i)

    except:
        pass

with open("JsonDump\\images.json", "w") as f:
    json.dump(ImgagesFound, f)