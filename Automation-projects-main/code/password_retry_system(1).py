
#stored password,  max attempts, attempts
correct_password = "secret123"
max_attempts = 3 
attempts = 0 

#check while loop conditions 
while attempts < max_attempts:
  #ask user password 
  input_password = input("Enter pour password: ")
  
  #check conditions 
  if input_password == correct_password:
    print("Access granted, Welcome!")
    break
  else:
    attempts += 1
    remaind_attempts = max_attempts - attempts
    print(f"you are remaind atrempts {remaind_attempts}")

else:
  print("The account locked, too many faild")
  
  
  
if attempts < max_attempts:
    response = input("do you want change password ('yes' or 'no':)  ").lower()
    if response == "yes":
        correct_password = input("Enter your new password: ")
        print("update password")
    elif response == "no":
        print("okay, cancelled change password")
    else:
        print("invalid input!, automated cancel ")