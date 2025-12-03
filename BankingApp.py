AccountBalance = 35000

Withdrawals = []

Deposits = []

while True:

    menu = input("Please select from the menu: \n1. Account Balance \n2. Deposit \n3. Withdraw \n4. Statement \nor Press q to exit: ")

    if menu == "Account Balance" or menu == "1":
        print(f"Your Account Balance is: {AccountBalance} ")

    
        n = input("Press x to continue or any key to exit.")



    elif menu == "Deposit" or menu == "2":
        x = int(input("How much amount do you want to be deposited? "))
        AccountBalance += x

        Deposits.append(x)
        print(f"{x} rs have been deposited into your bank account.")
        print(f"Your new balance is {AccountBalance}.")

    elif menu == "Withdraw" or menu == "3":
        y = int(input("How much amount do you want to withdraw: "))
        if 0 < y <= AccountBalance:

            Withdrawals.append(y)
            
            AccountBalance -= y
            print(f"{y} rs have been withdrawn from your account.")
            print(f"Your new account balance is {AccountBalance}.")

        else:
            print("Invalid Amount.")    
    elif menu == "Statement" or menu == "4":

        ask = input("1. Deposit Statement \n2. Withdrawal Statement \n3. Both?")

        if ask == "Deposit Statement" or ask == "1":

            print(Deposits)
        
        elif ask == "Withdrawal Statement" or ask == "2":

            print(Withdrawals)

        elif ask == "Both" or ask == "3":
            print(f"Your Deposits are: {Deposits} \nYour Withdrawals are: {Withdrawals}" )


    elif menu == "q":
        break

    else:
        print("Please Choose the Correct Option.")