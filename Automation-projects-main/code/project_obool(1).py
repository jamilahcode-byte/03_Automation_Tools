#mini project: boolean automation 
files = ["a.txtx", "b.txt"]
internet_connected =  False
is_logged_in = False

#check conditions 
if files and internet_connected and is_logged_in:
  print("Automation start sending...")
else:
  print("Automation cannot start")
  if not files:
    print("❌️ Not files to send")
  if not internet_connected:
    print("❌️ Not internet connection")
  if not is_logged_in:
    print("❌️ user Not  logged in")