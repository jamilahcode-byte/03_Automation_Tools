#=== Max of three calculator ===
print("=" * 25)
print("=== MAXIMUM OF THREE NUMBER ===")
print("=" * 25)

#get numbers from user
number_string = input("Enter the three number and separator by comma: ").split(",")

number = []

for num in number_string:
    number.append(float(num))
print(number)
 
if number:
    print(f"The largest number is: {max(number)}")
else:
    print("empty the list  numbers")


#other ways
#=== Max of three calculator ===
print("=" * 25)
print("=== MAXIMUM OF THREE NUMBER ===")
print("=" * 25)

#get numbers from user
number_string = input("Enter the three number and separator by comma: ").split(",")

number = eval(", ".join(number_string))
 
if number:
    print(f"The largest number is: {max(number)}")
else:
    print("empty the list  numbers")