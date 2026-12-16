
name=""
balance=0
while True:
    print("\n1. create account")
    print("2. check balance")
    print("3. deposit money")
    print("4. withdraw money")
    print("5. exit")
    choice=input("enter your choice:")
    if choice=="1":
        name=input("enter your name:")
        balance=float(input("enter amount:"))
        if balance<0:
            print("invalid deposit amount")
            balance=0
            name=""
        else:
            print("account created successfully")
            print("account holder:",name)
            print("balance:",balance)
    elif choice=="2":
        if name=="":
            print("please create an account first")
        else:
            print("account holder:",name)
            print("available balance:",balance)
    elif choice=="3":
        if name=="":
            print("please create an account first")
        else:
            amount=float(input("enter deposit amount: "))
            if amount>0:
                balance=balance+amount
                print("money deposited successfully")
                print("new balance:",balance)
            else:
                print("invalid amount")
    elif choice=="4":
        if name=="":
            print("please create an account first!")
        else:
            amount=float(input("enter withdraw amount: "))
            if amount > 0 and amount <=balance:
                balance = balance-amount
                print("money withdrawn successfully")
                print("remaining balance:",balance)
            else:
                print("insufficient balance or invalid amount")

    elif choice=="5":
        print("thank you for using banking management system")
        break
    else:
        print("invalid. try again")
