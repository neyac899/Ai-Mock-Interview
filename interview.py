from question_bank import q_b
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
                self.selq.append(q.q)


    def ans(self):
        for i in self.selq:
            ans=input(i+"\n")
            self.answer.append({"Question":i,"Answer":ans})


    


