import json 
import os
from datetime import date


file= "storage.json"


def save(name,domain,score,gr):
    data=[]
    if os.path.exists(file):
        with open(file) as f:
            data=json.load(f)

    data.append({"Name:":name,"Domain:":domain,"Score:":score,"Grade:":gr,"Date:":str(date.today())})


    with open (file,"w") as f:
        json.dump(data,f,indent=2)


def show():
     with open(file,"r") as f:
          res=json.load(f)
          return res