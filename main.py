

from user import user_details
from interview import ans,grade



print("====AI Mock Interview===")

name,domain,levrl,itype,con_start=user_details()
print(f"Hello {name.title()} Welcome to AI mock interview platform")
print(f"Selected Domain:{domain.title()}")
print(f"Type of interview:{itype.title()}")



    
if con_start.lower()=="yes":
    score=ans(itype)
    gr=grade(score)
    print("Score:",score)
    print(gr)
else:
    print("Let's continue Later")



print("Interview Completed Your scores are Stored")