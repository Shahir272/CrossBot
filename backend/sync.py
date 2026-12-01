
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

    shared_dir = os.path.realpath("/mnt/Os")

    shared_dir = os.path.realpath("/mnt/Os")

    def get_destination(relative_path):

        destination = os.path.abspath(
            os.path.join(shared_dir, relative_path)
        )

        print("\nDEBUG:")
        print("Relative path:", repr(relative_path))
        print("Shared directory:", shared_dir)
        print("Destination:", Destination)
        print("Common path:", os.path.commonpath([shared_dir, destination]))

        if os.path.commonpath([shared_dir, destination]) != shared_dir:
            raise ValueError("Invalid destination path")

        return destination

    # Copy new files
    for path in changes["new"]:

        relative_path = new_data[path]["path"]

        destination = get_destination(relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("New file copied:", relative_path)

    # Update modified files
    for path in changes["modified"]:

        relative_path = new_data[path]["path"]

        destination = get_destination(relative_path)

        os.makedirs(os.path.dirname(destination), exist_ok=True)

        shutil.copy2(path, destination)

        print("File updated:", relative_path)

    # Move deleted files to trash
    for path in changes["deleted"]:

        relative_path = old_data[path]["path"]

        destination = get_destination(relative_path)

        if os.path.isfile(destination):

            trash_path = get_destination(
                os.path.join(".crossboot_trash", relative_path)
            )

            os.makedirs(os.path.dirname(trash_path), exist_ok=True)

            shutil.move(destination, trash_path)

            print("File moved to trash:", relative_path)

    # Update metadata only after successful operations
    with open("shadata.json", "w") as file:
        json.dump(new_data, file, indent=4)

    print("Synchronization completed")
