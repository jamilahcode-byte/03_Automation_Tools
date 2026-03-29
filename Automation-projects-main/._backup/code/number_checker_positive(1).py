#=== WELCOME TO CHECKER NUMBER POSITIVE/NEGATIVE/ZERO ===
print("=" * 40)
print("=== CHECKER NUMBER POSITiVE/NEGATIVE/ZERO ===")
print("=" * 40)

#get number from user
number = float(input("Enter your checker number: "))

#check condition 
if number > 0:
  print(f"The number {number} is positive")
elif number < 0:
  print(f"The number  {number} is negative")
else:
  print(f"The number {number} is zero")