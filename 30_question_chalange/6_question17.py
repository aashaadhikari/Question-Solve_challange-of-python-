"""
Question: Write a program that computes the net amount of a bank account based a transaction log from console input. The transaction 
log format is shown as following: D 100 W 200

D means deposit while W means withdrawal. Suppose the following input is supplied to the 
program: D 300 D 300 W 200 D 100 Then, the output should be: 500

Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
"""

Total_amount = 0

while True:
    print("\n===bank process=====")
    print("1. deposite")
    print("2. withdrawl")
    print("3. exit")

    

    choice = input("Enter your choice: ")
    
    

    if choice == "3":
        print("process closed")
        break

    elif choice == "1":
        Deposit = int(input("Enter deposite amount: "))
        Total_amount =  Total_amount + Deposit
        
        

    elif choice == "2":
        WithDrawal = int(input("Enter withdrawal amount: "))
        if Total_amount >= WithDrawal:
            Total_amount = Total_amount - WithDrawal
           
        else:
            print("You don't have enough money")
    else:
        print("Invalid  process")


    print("Total balance", Total_amount)
