#simple with operations 
print("=" * 30)
print("=== WELCOME TO CALCULATOR NUMBERS ===")
print("=" * 30)

while True:
    print("The calculator is ready!")
    
    #get numbers, operate from user
    num1 = float(input("Enter your first number: "))
    num2 = float(input("Enter your second number: "))
    ope = input("Enter operations (+, -, *, /): ")
    
    #check choice user then do calculation
    if ope == "+":
        result = num1 + num2
    elif ope == "-":
        result = num1 - num2
    elif ope == "*":
        result = num1 * num2
    elif ope == "/":
        #check if number can divide
        if num2 == 0:
            print('Cannot division by zero!')
            continue 
        else:
            result = num1 / num2
    else:
        print("Invalid operator!")
        continue
    print("result:", result)
    
    #ask user If they want 
    again = input("Do you want to calculate agian ('yes' or 'no'): ").lower()
    if again != "yes":
        print("Thank you for coming to calculator")
        break
    else:
       print("Let’s calculation again\n")