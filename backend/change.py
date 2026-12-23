import json

def jsontodict():

    with open("shadata.json", "r") as file:
        dold = json.load(file)

    with open("shadatanew.json", "r") as file:
        dnew = json.load(file)

    change = {
        "new": [],
        "modified": [],
        "deleted": []
    }

    for path in dnew:

        if path not in dold:
            change["new"].append(path)

        elif dnew[path]["sha"] != dold[path]["sha"]:
            change["modified"].append(path)

    for path in dold:

        if path not in dnew:
            change["deleted"].append(path)

    return change