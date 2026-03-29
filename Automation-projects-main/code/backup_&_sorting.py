import os, shutil 

categories = ["Images", "Vidoes", "Docs", "Backups"]
#create each folder 
for folder in categories:
  os.makedirs(folder, exist_ok=True)
  
source = "./Download"

for file in os.listdir(source):
  file_path = os.path.join(source, file)
  if os.path.isfile(file_path):
    shutil.copy(file_path, "Backup_file")
    print(f"Copy {file} to Backup_file")
    if file.endswith((".jpg", ".jpeg", ".png")):
      shutil.move(file_path, "Images/")
    elif file.endswith((".pdf", ".txt")):
      shutil.move(file_path, "Documents")
    elif file.endswith((".Apk", ".zip")):
      shutil.move(file_path, "Program")
    print("Proccess:", file)