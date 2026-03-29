import os 
import shutil 
from datetime import datetime 
#get current folder 
src = "."
#category folders check exist 
categories = {
  ".pdf": "pdfs",
  ".txt": "texts",
  ".csv": "csvs",
  "jpg": "image",
  "png": "image"
}

for folder in set(categories.values()):
  os.makedirs(folder, exist_ok=True)

for item in os.listdir(src):
  item_path = os.path.join(src, item)
  if os.path.isfile(item_path):
    name, ext = os.path.splitext(item)
    if ext in categories:
      dst = categories[ext]
      dst_path = os.path.join(dst, item)
      try:
        shutil.move(item_path, dst_path)
        with open("log.txt1", "a") as log:
          log.write(f"\n\n{datetime.now()} -{item} moved from {src} to {dst}")
      except Exception as error:
        print(f"Error: moving {item}",error)
print("File organization complate!")