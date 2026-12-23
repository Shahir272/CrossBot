
import os
import json
import shutil


def synchronize(change):

    shared_dir = os.path.realpath("/mnt/Os")

    with open("shadatanew.json", "r") as file:
        new_data = json.load(file)

    with open("shadata.json", "r") as file:
        old_data = json.load(file)

    def get_destination(relative_path):

        destination = os.path.abspath(
            os.path.join(shared_dir, relative_path)
        )

        if os.path.commonpath(
            [shared_dir, destination]
        ) != shared_dir:
            raise ValueError("Invalid destination path")

        return destination

    # Copy new files
    for path in change["new"]:

        relative_path = new_data[path]["path"]
        destination = get_destination(relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("New file copied:", relative_path)
        
    for path in change["modified"]:

        relative_path = new_data[path]["path"]
        destination = get_destination(relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("File updated:", relative_path)

    for path in change["deleted"]:

        relative_path = old_data[path]["path"]
        destination = get_destination(relative_path)

        if os.path.isfile(destination):

            trash_path = get_destination(
                os.path.join(".crossboot_trash", relative_path)
            )

            os.makedirs(os.path.dirname(trash_path), exist_ok=True)

            shutil.move(destination, trash_path)

            print("File moved to trash:", relative_path)

    with open("shadata.json", "w") as file:
        json.dump(new_data, file, indent=4)

    print("Synchronization completed")
