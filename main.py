from interview import Session






print("====AI Mock Interview===")

name=input("Enter your name:")
domain=input("Enter you Domain:")
diff=input("Enter the dificulty level:")
roundt=input("Enter Behavioral/Technical:")


sess=Session(name,domain,diff,roundt)
sess.disq()
sess.ans()
print(sess.answer)

