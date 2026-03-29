#=== Max of three calculator ===
print("=" * 25)
print("=== MAXIMUM OF THREE NUMBER ===")
print("=" * 25)

#get numbers from user
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
third_number = float(input("Enter the third number: "))

#check numbers largest
if first_number >= second_number and first_number >= third_number:
  print(f"The number {first_number} is largest number.")

elif second_number >= first_number and second_number >= third_number:
  print(f"The number {second_number} is largest number.")

else:
  print(f"The number {third_number} is largest number.")