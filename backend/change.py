import json
d={}
def jsontodict():
    global d
    with open("shadata.json","r") as file:
        d=json.load(file)
    return changedetect()

    

def changedetect():

    with open("shadata.json", "r") as f:
        dold = json.load(f)

    with open("shadatanew.json", "r") as fnew:
        dnew = json.load(fnew)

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
            
  