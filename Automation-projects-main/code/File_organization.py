
import os, shutil

def file_organize(**folders):#dict {"txt"; "TextFile"
  for ext, folder in folders.items(): # txt, Folder
    os.makedirs(folder,exist_ok=True)#TextFile
    for file in os.listdir("."):#[file.csv, file.txt, file.png,file.pdf]
      if file.endswith(f".{ext}"):#file.txt pass
        shutil.move(file, folder)#file.txt -> TextFile 
  print("Organozation done")

#'calling functions'
file_organize(txt = "TextFolder", csv = "Csvs", png = "Image", jpg = "Image", pdf = "Documents", json = "API", zip = "ZipFolder", xlsx = "ExcelFolder", log = "LogFolder", md = "MdFolder", mp4 = "mp4Folder")