import json
d={}
def jsontodict():
    global d
    with open("shadata.json","r") as file:
        d=json.load(file)
    print(d)
  