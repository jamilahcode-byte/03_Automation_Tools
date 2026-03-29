print("=" * 25)
print("Welcome to calculator".center(25))
print("=" * 25)

while True:
  print("Let’s calculator numbers\n")
  
  #ask user numbers, operate 
  try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    ope = input("Enter operation (+, -, *, /, //, %, **): ")
  except ValueError:
    print("Error: please enter number valid numbers!")
    continue
  
  #check operate then calculate 
  if ope == "+":
    result = num1 + num2
  elif ope == "-":
    result = num1 - num2
  elif ope == "*":
    result = num1 * num2
  elif ope == "/":
    if num2 == 0:
        print("Error: Cannot division by zero!")
        continue 
    else:
        result = num1 / num2
  elif ope == "%":
    result = num1 % num2
  elif ope == "//":
    if num2 == 0:
      print("Error: Cannot division by zero!")
      continue 
    else:
      result = num1 // num2
  elif ope == "**":
    result = num1 ** num2
  else:
    print("Invalid operator!")
    continue
  print("result:", round(result, 2))
  
  #ask user if wdnt calculate again
  again = input("Do you want to calculate again ('yes' or 'no'): ").lower()
  if again != "yes":
    print("Thank you for using calculator")
    break 
  else:
    print("Let’s calculation again\n")
