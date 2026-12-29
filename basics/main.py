from session import Session
from results import save,show






print("====AI Mock Interview===")

name=input("Enter your name:")
domain=input("Enter you Domain:")
diff=input("Enter the dificulty level:")
roundt=input("Enter Behavioral/Technical:")


sess=Session(name,domain,diff,roundt)
sess.disq()
ans=sess.ans()
save(name,domain,diff,roundt,ans)
print(show())



