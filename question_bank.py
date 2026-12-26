import json
from Question import Question 

with open("question.json","r") as file:
    data=json.load(file)

q_b=[]
for q in data["questions"]:
    obj=Question(q["qid"],q["question"],q["difficulty"],q["domain"],q["roundType"],q["expected_concepts"])


    q_b.append(obj)
