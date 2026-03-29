#part1:->Header (title)
print("=" * 30)
print("=== WELCOME TO CALCULATOR NUMBERS ===".center(25))
print("=" * 30)

#part2: history storage
history = []

#part3: infinite loop
while True:
    
    #part4: menu option 
    print("""
    \nSelect an operation:
    1.Addition (+)
    2.Subtraction (-)
    3.Multiplication (*)
    4.Division (/)
    5.Floor Division (//) 
    6.Modules (%)
    7.power (**)
    8.Show History 
    9.Exit
      """)
      
    #part5: user choice
    choice = input("Enter choice number (1-9): ")
    
    #part6: Exit
    if choice == "9":
        print("Thank you for using calculator")
        break
    
    #part7: History handling
    elif choice == "8":
        if not history:
            print("NO calculation yet")
        else:
            print("Calculations history (last 5):")
            for his in history[-5:]:
                print(his)
        continue 
    
    #part8: Get numbers 
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: please enter valid number!")
        continue
    
    #part9: perform Calculation
    try:
        if choice == "1":
            result = num1 + num2
            ope = "+"
        elif choice == "2":
            result = num1 - num2
            ope = "-"
        elif choice == "3":
            result = num1 * num2
            ope = "*"
        elif choice == "4":
            if num2 == 0:
                print("Error: cannot division by zero!")
                continue
            else:
                result = num1 / num2
                ope = "/"
        elif choice == "5":
            if num2 == 0:
                print("Error: cannot division by zero!")   
                continue
            else:
                result = num1 // num2
                ope = "//"    
        elif choice == "6":
            result = num1 % num2
            ope = "%"   
        elif choose == "7":
            result = num1 ** num2
            ope = "**"
        else:
            print("Invalid choose")
            continue
        
        #part10: show result
        result = round(result, 2)
        print(f"Result: {num1} {ope} {num2} = {result}")
        
        #part11: save to history 
        history.append(f"{num1} {ope} {num2} = {result}")
        
        #part12: Error handling 
    except Exception as e:
        print(f"Error: {e}")
        continue