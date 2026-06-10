numberlist=[]
def showmen():
    print(""""
          1.add
          2.update
          3.delet
          4.exit or quit
          5.view
          """)
    def askuser():
        choice=input("enter choice:")
        return choice
    def add():
        username=input("enter name:")
        usernumber=input("enter number:")
        contact={
            "name":username,
            "number":usernumber}
        numlist.append(contact)
        print("contact saved")
        def view():
            print(numberlist)
            while true:
                showmen()
                choice=askuser()
                match(choice):
                    case1 :
add():6