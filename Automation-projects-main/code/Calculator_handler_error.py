
def add(num1, num2):
  return num1 + num2
def subtract(num1, num2):
  return num1 - num2
def multiply(num1, num2):
  return num1 * num2
def divide(num1, num2):
  try:
    return num1 / num2
  except ZeroDivisionError:
    return "Error: cannot division by zero!"

def input_user():
  while True:
    try:
      num1 = int(input("Enter first numbe: "))
      num2 = int(input("Enter second number: "))
      return num1, num2 
    except ValueError:
      print("Error: enter valid numbers!")
      
def main():
  print("=" * 30)
  print("=== CALCULATOR NUMBERS TOOLs".center(30))
  print("=" * 30)
  while True:
    choice = input("Enter your choice number: \n1.Add numbers \n2.Subtract numbers \n3.Mulriply numbers \n4.Divide numbers \n5.Exit app \n-> ")
    if choice == "1":
      num1, num2 = input_user()
      print(f"Addition: {add(num1, num2)}")
    elif choice == "2":
      num1, num2 = input_user()
      print(f"Subtraction: {subtract(num1, num2)}")
    elif choice == "3":
      num1, num2 = input_user()
      print(f"Multipliction: {multiply(num1, num2)}")
    elif choice == "4":
      num1, num2 = input_user()
      print(f"division: {divide(num1, num2)}")
    elif choice == "5":
      print("Thank for using app calculator")
      break
    else:
      print("Invalid number choice")
main()