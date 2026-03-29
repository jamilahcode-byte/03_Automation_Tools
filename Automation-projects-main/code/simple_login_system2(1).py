#=== WELCOME LOGIN SYSTEM ===
print("=" * 25)
print("=== PROGTAM LOGIN SYSTEM ===")
print("=" * 25)

#username and password correct
username = "Kalidcode"
password = "Continue123"

#get inputs from user 
username_input = input("Enter your name: ").strip()
password_input = input("Enter your password: ").strip()

#check inputs
if username_input == username and password_input == password:
  print("login successful ✅️")
else:
  print(("Access denied ❌️"))