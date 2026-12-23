
from hasher import calculate_hash
from scanner import scan_files
from change import jsontodict
from sync import synchronize
import json
import os

source_dir = "/home/shahir/mnt"

files = scan_files(source_dir)

shadatas = {}

for file in files:

    filename = file["full_path"]

    shadatas[filename] = {
        "path": file["relative_path"],
        "sha": calculate_hash(filename)
    }

with open("shadatanew.json", "w") as file:
    json.dump(shadatas, file, indent=4)

change = jsontodict()

print(change)

synchronize(change)

