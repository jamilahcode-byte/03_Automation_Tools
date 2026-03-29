
#Welcome number Check even/odd
print("=" * 20)
print("=== CHECK NUMBER ODD/EVEN ===")
print("=" * 20)

#get from user number
num = float(input("Enter the number: "))

#check odd or even
if num % 2 == 0:
  print(f"the number {num} is even")
else:
  print(f"the number {num} is odd")
  