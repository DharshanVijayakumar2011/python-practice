class Personal:
    def personalinfo(self, name, mail, mobile, address):
        print("***Personal information***")
        print("Personal Information")
        print("Name    :", name)
        print("Email   :", mail)
        print("Mobile  :", mobile)
        print("Address :", address)


class education(Personal):
    def markinfo(self,engmark,mathmark,scimark):
        total=engmark + mathmark + scimark
        percentage= total / 3
        print("***Educational information***")
        print("Eng mark :",engmark)
        print("Math mark :",mathmark)
        print("Scince mark :",scimark)
        print("Total :",total)
        print("percentage :",percentage,"%")

class bank(education):
    def bankinfo(self,acc_no,bank_name,branch_name,IFSC_code,balance):
        print("***Bank information***")
        print("Account number :",acc_no)
        print("Bank name :",bank_name)
        print("Branch name",branch_name)
        print("IFSC code",IFSC_code)
        print("Avaible balance :",balance)

obj=bank()
name=input("Enter the name :")
gmail=input("Enter the mail id :")
mobile=input("Enter the mobile number :")
address=input("Enter the address :")
engmark=int(input("Enter English Mark :"))
mathmark=int(input("Enter Maths mark :"))
scimark=int(input("Enter Scince mark :"))
accno=int(input("Enter the account number :"))
bankname=input("Enter the Bank name :")
branchname=input("Enter branch name :")
ifscccode=input("Enter IFSC code :")
balance=int(input("Enter the bank balance :"))
obj.personalinfo(name,gmail,mobile,address)
obj.markinfo(engmark,mathmark,scimark)
obj.bankinfo(accno,bankname,branchname,ifscccode,balance)