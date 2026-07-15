class claculator:    
    def calc():
        print("weclome")
        print("press 1 to add")
        print("press 2 to sub")
        print("press 3 to multiply")
        print("press 4 to divide")
        c=int(input("Enter the option :"))
        a=int(input("Enter the number :"))
        b=int(input("Enter the second number :"))
        if c==1:
            print(a+b)
        elif c==2:
            print(a-b)
        elif c==3:
            print(a*b)
        elif c==4:
            print(a/b)
            if a==0:
                print("infinity")
        else:print("Enter a valid option")
    calc()