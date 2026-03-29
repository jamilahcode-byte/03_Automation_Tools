import shutil, os #module shutil and os 
src = "." # get current directory ex "/storage/emulated/0
categories = {
  ".txt": "TextFile",
  ".csv": "Csvs",
  ".pdf": "Documents",
  ".png": "Image",
}# for key-value categories[".txt"] -> "TestFile"

for file in os.listdir(src):#["file.txt", camera, vidoe_folder, backup, "file.png", "file.csv"]
  if os.path.isfile(file):#if is file pass if not fail and skip
    name, ext = os.path.splitext(file) #give [file, .txt]
    if ext in categories: #.txt in {".txt": "Textfile"
      src_path = os.path.join(src, file)#/Storage/emulated/0/file 
      dst_path = os.path.join(os.getcwd(), categories[ext],  file)#TextFile /file 
      print(dst_path)
      shutil.move(src_path, dst_path)
print("✅️Files organized successfully")