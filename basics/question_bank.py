import json
from Question import Question 
from pathlib import Path

file_path = Path(__file__).parent / "question.json"

with open(file_path,"r") as file:
    data=json.load(file)

q_b=[]
for q in data["questions"]:
    obj=Question(q["qid"],q["question"],q["difficulty"],q["domain"],q["roundType"],q["expected_concepts"])


    q_b.append(obj)
