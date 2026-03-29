import os 
from datetime import datetime 

folder = "."
to_delete = [".tmp", ".log", ".bak"]

for file in os.listdir(folder):
  if os.path.isfile(file):
    name, ext = os.path.splitext(file)
    if ext in to_delete:
      os.remove(file)
      with open("delete_log.txt", "a") as file_log:
        file_log.write("=" * 10 + "\n")
        file_log.write(f"\n\n{datetime.now()} delete - {file}\n")
print("file cleaned!")