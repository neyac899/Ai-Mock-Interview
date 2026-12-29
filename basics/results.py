import json 
import os
from datetime import date


from pathlib import Path

file = Path(__file__).parent / "storage.json"


def save(name,domain,diff,roundt,ans):
    data=[]
    if os.path.exists(file):
        with open(file) as f:
            data=json.load(f)

    data.append({"Name:":name,"Domain:":domain,"diffculty:":diff,"Round Type:":roundt,"Score":ans,"Date:":str(date.today())})


    with open (file,"w") as f:
        json.dump(data,f,indent=2)


def show():
     with open(file,"r") as f:
          res=json.load(f)
          return res