def cannot_empty(text):
    
    while True:
        value=input(text).strip()
        if value:
            return value
        print(f"{value} cannot be empty")



def onlybt(text):
    
    while True:
        value=input(text)
        if value.lower() in ("behavioural","technical"):
            return value
        print("Please enter only Behavioural or technical")

            


def user_details():
    name=cannot_empty("Enter your name:")
    domain=cannot_empty("Enter your domain:")
    level=cannot_empty("Enter the complexity level of the interview:")
    itype=onlybt("Enter the type of interview(Behavioural/technical):")
    con_start=input("Enter yes to start the interview :")

    return name,domain,level,itype,con_start

    






