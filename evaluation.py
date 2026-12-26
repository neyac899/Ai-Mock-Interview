
class evaluator:

    def chck(self,q,ans):
        answer=q.exp
        crct=[]

        for i in answer:
            
            if i.lower() in ans.lower():
                crct.append(i)

        total=len(answer)
        matched=len(crct)

        if matched==0:
            score=0
        else:
            score=matched/total*10
            
        return {"score":score}
        

    
    
    

    





