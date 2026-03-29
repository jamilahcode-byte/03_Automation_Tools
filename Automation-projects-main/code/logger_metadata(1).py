import os 
import time 


folder = f"{os.getcwd()}/KalidPydroid3/Week2"

with open("log.txt", "w") as file_log:
  file_log.write("--" * 20 + "\n")
  for file in os.listdir(folder):
    file_path = os.path.join(folder, file)
    if os.path.isfile(file_path):
      file_size = os.stat(file_path).st_size
      mod_time = os.stat(file_path).st_mtime
      filename = os.path.basename(file_path)
      
      file_log.write(f"\nFilename: {filename}")
      file_log.write(f"\nFile Size: {file_size}bytes")
      file_log.write(f"\nModification File: {time.ctime(mod_time)}\n\n")
print("Saved log.txt with metadata")
    