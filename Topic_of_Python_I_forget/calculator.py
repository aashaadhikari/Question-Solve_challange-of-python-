"""
making calculator
"""

while True:
# while moperator != 'Q':
    print("\n=====calculator====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Divide")
    print("5. Modules")
    print("5. Exit")

    # choice = int(input("Enter your choice: "))
    #   puting in then don't put string in if else condition
    choice = input("Enter your choice: ")
    Fusre_input= float(input("Enter the first number: "))
    Susre_input= float(input("Enter the second number: "))

    if choice =="6":
        print("Calculator Closed")

    elif choice == "1":
        print(Fusre_input + Susre_input)

    elif choice == "2":
        print(Fusre_input - Susre_input)

    elif choice == "3":
        print(Fusre_input * Susre_input)

    elif choice == "4":
        if Susre_input != 0:
            print(Fusre_input / Susre_input)
        else:
            print("Division by Zero is not allowed")


    elif choice == "5":
        if Susre_input != 0:
            print(Fusre_input % Susre_input)
        else:
            print("Division by Zero is not allowed")

    else:
        print("Invalide choice")



    

    


    # moperator = input('+ Add, - Subtract, / Divide, X or * to Multiply, OR Q to Quit: ' ).upper()
    # if moperator == 'Q':
    #     break

    # usreF_input= int(input("Enter the first number: "))
    # usreS_input= int(input("Enter the second number: "))
    # if moperator == '+':
    #     print(usreF_input + usreS_input)
    # elif moperator == '-':
    #     print(usreF_input - usreF_input)
    # elif moperator == '/':
    #     print(usreF_input / usreS_input)
    # elif moperator == '*' or moperator == 'X':
    #     print(usreF_input * usreS_input)

    # else:
    #     print("Invalid Operator")

