#mini project: Dictionaries 
emails = {
  "client1@example.com": "sent",
  "client2@example.com": "pending",
  "client3@example.com": "fail"
}

print("Email Automation Report")
print("_" * 20)

for client, status in emails.items ():
  print(f"{client} -> {status}")
#update status

emails["client2@example.com"] = "sent"
print("\nupdated Report:")

for client, status in emails.items ():
  print(f"{client} -> {status}")
