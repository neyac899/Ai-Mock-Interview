from question_bank import q_b
from evaluation import evaluator
class Session:
    def __init__(self,name,domain,diff,roundt):
        self.name=name
        self.domain=domain
        self.diff=diff
        self.roundt=roundt
        self.selq=[]
        self.answer=[]

    def disq(self):
        for q in q_b:
            if q.domain==self.domain and q.diff==self.diff and q.roundType==self.roundt:
                self.selq.append(q)


    def ans(self):
        
        ev1=evaluator()
        print(len(self.selq))
        for i in self.selq:
            an=input(i.q+"\n")
            self.answer.append({"Question":i,"Answer":an})

            result=ev1.chck(i,an)
            print(result)



    


