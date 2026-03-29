print("=" * 30)
print("=== WELCOME TO Temperature Converts ===".center(25))
print("=" * 30)


while True:
  print("""\n
 Enter your choice number
 1. for Celsius → Fahrenheit
 2. for Fahrenheit → Celsius
 3. for Celsius → Kelvin
 4. for Kelvin → Celsius
 5. for Exit
  """)
  choice = input("Enter your choice number: ")
  
  if choice == "1":
    try:
      #strp1 simple Celsius 
      Celsius = float(input("Enter  temperature in Celsius: "))
      #change to Fahrenheit 
      Fahrenheit = (Celsius * 9 / 5) + 32
    except ValueError:
     print("Error: please enter valid number!")
     continue
    else:
        #display result
        print(f"The temperature {Celsius}°c equal: {Fahrenheit:.2f}°F")
    
  elif choice == "2":
    try:
      #step2 Add Fahrenheit -> Celsius
      Fahrenheit =float(input("Enter temperature in Fahrenheit: "))
      #change to Celsius
      Celsius = (Fahrenheit - 32) * 5 / 9
    except ValueError:
      print("Error: please enter valid number!")
      continue
    else:
      #display result
      print(f"The temperature {Fahrenheit}°F equal: {Celsius:.2f}°C")
    
  elif choice == "3":
    try:
      #step3 Celsius -> Kelvin 
      Celsius = float(input("Enter temperature in Celsius: "))
      #change to Kelvin
      Kelvin = Celsius + 273.15
    except ValueError:
      print("Error: please enter valid number!")
      continue
    else:
      #display result 
      print(f"The temperature {Celsius}°C equal: {Kelvin:.2f} K")
  elif choice == "4":
    try:
      #step3 Kelvin -> Celsius
      Kelvin = float(input("Enter temperature in Kelvin:  "))
      #change to Kelvin
      Celsius = Kelvin - 273.15
    except ValueError:
      print("Error: please enter valid number!")
      continue
    else:
      #display result 
      print(f"The temperature {Kelvin} K equal: {Celsius:.2f}°C")
  elif choice == "5":
    print("Thank you for using convert temperature")
    break
  else:
    print("Invalid choice")
    