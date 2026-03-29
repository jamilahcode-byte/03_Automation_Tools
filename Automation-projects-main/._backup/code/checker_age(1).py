#--- The checker age -----
print("=" * 20)
print("=== PROGTAM CHECKER AGE ===")
print("=" * 20)

#get age from user
user_age = int(input("Enter your age: "))

#check age
if user_age >= 18:
  print("You are an adult.")
else:
  print("You are a minor.")