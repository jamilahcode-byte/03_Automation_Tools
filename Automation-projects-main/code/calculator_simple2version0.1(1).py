
#PROJECT 

def add(num1, num2):
  return num1 + num2
def subtract(num1, num2):
  return num1 - num2
def multiply(num1, num2):
  return num1 * num2
def division(num1, num2):
  try:
    return num1 / num2
  except Exception as e:
    print(f"Error: {e}")

#get numbers, operates from user
def input_user():
  while True:
    try:
      first_number = float(input("Enter your first number: "))
      second_number = float(input("Enter your second number: "))
      choose = int(input("Enter your choice number\n1.addition numbers\n2.Substract numbers\n3.Multiply numbers\n4.Division number\n5.Exit now: "))
      return choose, first_number, second_number
    except:
       print("invalid number!, please Enter valid number")
  

def main_func():
  while True:
    #calling input user function
    choose, first_number, second_number = input_user()
    
    result = None
    
    #chevk continue
    if choose == 1:
      result = add(first_number, second_number)
    elif choose == 2:
      result = subtract(first_number, second_number)
    elif choose == 3:
      result = multiply(first_number, second_number)
    elif choose == 4:
      result = division(first_number, second_number)
    elif choose == 5:
      print("Thank you, please feedback give me")
    else:
      print("Invalid choose number please enter number in list")
    print(result)
    
main_func()