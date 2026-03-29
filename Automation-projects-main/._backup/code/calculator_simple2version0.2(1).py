#simple with operations 
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))
ope = input("Enter operations (+, -, *, /): ")

try:
    if ope == "+":
        result = num1 + num2
    elif ope == "-":
        result = num1 - num2
    elif ope == "*":
        result = num1 * num2
    elif ope == "/":
        if num2 == 0:
            print('Cannot division by zero!')
            result = None
        else:
            result = num1 / num2
    else:
         print("Invalid operator!")
    if result is not None:
         print(result)
except ValueError:
    print("please enter valid number!")

