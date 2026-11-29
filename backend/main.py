from hasher import calculate_hash
from scanner import scan_files
from change import jsontodict
import json
import os

files=scan_files()
print(files)
shadatas={}

for filename in files:
    shadatas[filename]={"path":os.path.relpath(filename),"sha":calculate_hash(filename)}

with (open("shadatanew.json","w")) as file:
    json.dump(shadatas,file,indent=4)

print(jsontodict())