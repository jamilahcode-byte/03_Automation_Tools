from datetime import datetime 

date_today = datetime.now().strftime("%Y-%m-%d-%H:%M:%S")

note = input("Enter your note: ")
with open("daily_notes.txt", "a") as file:
    file.write(f"\n==== {date_today} ===\n")
    file.write(note + "\n")
    file.write("\n----------------")
print("Note saved successfully!")