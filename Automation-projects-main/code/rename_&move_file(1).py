import os
from datetime import datetime 

src_folder = f"{os.getcwd()}"
backup_folder = "Backup"

if not os.path.exists(backup_folder):
  os.makedirs(backup_folder)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

for filename in os.listdir(src_folder):
  if filename.startswith("h"):
    src_path = os.path.join(src_folder, filename)
    new_filename = filename.replace(".txt", f"_{timestamp}.txt")
    renamed_path = os.path.join(src_folder,new_filename)
      
    os.rename(src_path, renamed_path)
      
    dst_path = os.path.join(backup_folder, new_filename)
    os.rename(renamed_path, dst_path)
    print(f"Moved {filename} to {backup_folder} as {new_filename}")