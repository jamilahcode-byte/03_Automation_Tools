import os, shutil
from datetime import datetime

def folder_cleaner(source="data", destination="processed"):
    # Create a dated folder inside 'processed'
    date_folder = datetime.now().strftime("%Y_%m_%d")
    final_path = os.path.join(destination, date_folder)
    os.makedirs(final_path, exist_ok=True)

    count = 0
    for file in os.listdir(source):
        file_path = os.path.join(source, file)
        if os.path.isfile(file_path) and file.endswith((".txt", ".csv")):
            shutil.move(file_path, os.path.join(final_path, file))
            count += 1

    print(f"✅ Moved {count} files to {final_path}")

def get_folder():
  """ get from user folder, destination """
  while True:
        folder = input("Enter folder path: ").strip()
        dest = input(f"Enter destination path (or press Enter to organize in {folder}): ").strip() or folder
        backup = folder + "_backup"
        if os.path.exists(folder):
            if not os.path.exists(backup):
                try:
                    shutil.copytree(folder, backup, dirs_exist_ok=True)
                    print(f"📁 {folder} backed up to {backup}")
                except Exception as error:
                    print(f"❌️ Error creating backup: {error}")
            else:
                print("📁 Backup already exists, skipping creation.")
            return folder, dest
        else:
            print("❌️ Incorrect folder path, try again")

folder, dest = get_folder()
folder_cleaner(folder, dest)