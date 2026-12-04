from Question import BEHAVIOURAL,TECHNICAL

def ans(itype):
    score=0
    if itype.lower()=="technical":
        for i,q in enumerate(TECHNICAL,start=1):
            an= input(f"{i}:{q["question"]}").lower()
            
            if chck(an,q["keywords"]):
                score+=2

    else:
        for i,q in enumerate(BEHAVIOURAL,start=1):
            input(f"{i}:{q["question"]}").lower()
            score+=2

    return score



def chck(an,key):
    return any(word in an for word in key)


def grade(score):
    if(score>=5):
        return "Strong"

    else:
        return "Need some practice"
    
