
#step1 Greting user 
print("_" * 25)
print("=" * 30)
print("WELCOME TO TEMPERATURE CONVERTS".center(35))
print("=" * 30)
print("-" * 25)

#step2 loop & menu 
while True:
  print("""
  \nSelect conversion type:
  1. Celsius --> Fahrenheit 
  2. Fahrenheit --> Celsius
  3. Celsius --> Kelvin 
  4. Kelvin --> Celsius
  5. Exist
  """)
  
  #sttp3 get choice from user
  choice = input("Enter choice (1-5): ")
  #doing choice from 5 to 1 
  
  #step4 Exit user 
  if choice == "5":
    print("Thank you for using converter!")
    break
  
  #step6 handling with try except for invalid number 
  try:
    temp = float(input("Enter the temperature: "))
  except ValueError:
    print("Error: please enter valid number!")
    continue
    
  #step6 convert all temperature 
  if choice == "1":
    #Celsius --> Fahrenheit
    result = (temp * 9 / 5) + 32
    print(f"{temp}°C = {result:.2f}°F")
  elif choice == "2":
    #Fahrenheit --> Celsius
    result = (temp - 32) * 5 / 9
    print(f"{temp}°F = {result:.2f}°C")
  elif choice == "3":
    #Celsius --> Kelvin 
    result = temp + 273.15
    print(f"{temp}°C = {result:.2f}K")
  elif choice == "4":
    #Kelvin --> Celsius 
    result = temp - 273.15 
    print(f"{temp}K = {result:.2f:.2f}°C")
  
 #step5 handling error 
  else:
    print("Invalid choice! please enter 1, 2, 3, 4 or 5.")
    continue   