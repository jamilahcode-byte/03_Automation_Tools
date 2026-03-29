#"=== CHECK SYTEM LOGING =="
username = "Kalidcode"
password = "python1234"

#get data check valid from user 
username_input = input("Enter your nsme: ")
password_input = input("Enter your password: ")

#check if correct 
if username_input == username and password_input == password:
  print("👍successful to login")
else:
  print("The wrong input denied login")
  