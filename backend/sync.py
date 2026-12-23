
import os
import json
import shutil


def synchronize(change):

    shared_dir = os.path.realpath("/mnt/Os")

    with open("shadatanew.json", "r") as file:
        new_data = json.load(file)

    with open("shadata.json", "r") as file:
        old_data = json.load(file)
        
    for path in change["new"]:

        destination = os.path.join(shared_dir, new_data[path]["path"])

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

    # Modified files
    for path in change["modified"]:

        destination = os.path.join(shared_dir, new_data[path]["path"])

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

    for path in change["deleted"]:

        destination = os.path.join(shared_dir, old_data[path]["path"])

        if os.path.isfile(destination):

            trash = os.path.join(
                shared_dir, ".crossboot_trash",
                old_data[path]["path"]
            )

            os.makedirs(os.path.dirname(trash), exist_ok=True)

            shutil.move(destination, trash)


    with open("shadata.json", "w") as file:
        json.dump(new_data, file, indent=4)

    print("Synchronization completed")
