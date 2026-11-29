
import os
import json
import shutil

def synchronize():

    with open("shadata.json", "r") as file:
        old_data = json.load(file)

    with open("shadatanew.json", "r") as file:
        new_data = json.load(file)

    changes = {
        "new": [],
        "modified": [],
        "deleted": []
    }

    # Detect changes
    for path in new_data:

        if path not in old_data:
            changes["new"].append(path)

        elif new_data[path]["sha"] != old_data[path]["sha"]:
            changes["modified"].append(path)

    for path in old_data:

        if path not in new_data:
            changes["deleted"].append(path)

    shared_dir = "/mnt/shared"

    for path in changes["new"]:

        relative_path = new_data[path]["path"]

        destination = os.path.join(shared_dir, relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("New file copied:", relative_path)

    for path in changes["modified"]:

        relative_path = new_data[path]["path"]

        destination = os.path.join(shared_dir, relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("File updated:", relative_path)

    trash_dir = os.path.join(shared_dir, ".crossboot_trash")

    for path in changes["deleted"]:

        relative_path = old_data[path]["path"]

        destination = os.path.join(shared_dir, relative_path)

        if os.path.isfile(destination):

            trash_path = os.path.join(trash_dir, relative_path)

            os.makedirs(os.path.dirname(trash_path), exist_ok=True)

            shutil.move(destination, trash_path)

            print("File moved to trash:", relative_path)

    with open("shadata.json", "w") as file:
        json.dump(new_data, file, indent=4)

    print("Synchronization completed")
