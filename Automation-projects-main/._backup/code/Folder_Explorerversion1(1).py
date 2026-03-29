#Smarter Folder Explorer
import os , logging

logging.basicConfig(level=logging.INFO)

#define function 
def explore_folder(path="."):
   #check if Path exists
   if not os.path.exists(path):
     logging.error("❌️ Folder does not exist!")
     return 
     
   #display current path
   logging.info(f"\n📁 Exploring: {os.path.abspath(path)}\n")
   
  # scan folder contents
   with os.scandir(path) as entries:
      	for entry in entries:
      		type = "📄 File" if entry.is_file() else "📁 Folder"
      		logging.info(f"{type}: {entry.name}")

#function ask user 
def input_user():
  #get from user path or currently path
  folder = input("Enter folder path: ") or "."
  
  explore_folder(folder)

input_user()