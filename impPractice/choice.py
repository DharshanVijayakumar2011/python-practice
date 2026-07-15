import register,login
def choose(): 
    print("press 1 to register \n press 2 to login")
    a=int(input("Enter your choice :"))
    if a==1:
        register.regis()
        print("register successful")
    elif a==2:
        login.log()
        print("login Successful")
    else:print("Enter valid option ")
