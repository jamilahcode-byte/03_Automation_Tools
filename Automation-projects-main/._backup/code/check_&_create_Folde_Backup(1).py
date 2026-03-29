import shutil, os 

File_path  = "/storage/emulated/0/KalidPydroid/Backup"

if not os.path.exists(File_path):
    os.mkdir(File_path)
    print('created back folder')
else:
  print("The folder backup is exists ")   
  