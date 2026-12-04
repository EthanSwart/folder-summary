from pathlib import Path
import os
import shutil

types = {}
source = input("Please enter the address of the folder you would like summarised: ").strip().strip('"')
if not Path(source).is_dir():
    print("That folder doesn't exist")
    raise SystemExit

for folder, subfolders, files in os.walk(source):
    for file in files:
        file_path = Path(folder, file)
        size = os.path.getsize(file_path)
        extension = os.path.splitext(file)[1][1:].lower()
        if extension in types:
            types[extension]["count"] += 1
            types[extension]["size"] += size
        else:
            types[extension] = {"count": 1, "size": size}

for item in types:
    size_mb = types[item]["size"] / (1024*1024)
    print(f"File: {item} has {types[item]["count"]} instances consisting of {size_mb:.2f} mbs")
