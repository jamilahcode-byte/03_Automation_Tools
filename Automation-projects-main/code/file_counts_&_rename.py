#first import module 
import os 
#Step1: path folder you want to organize 
count = 1
folder = "/storage/emulated/0/"
#Step2: list every things inside it 
for item in os.listdir(folder):
  #Step3:Full path
  path = os.path.join(folder, item)
  #Step4: Check it is a file 
  if os.path.isfile(path):
    #Step5: Get Extension
    Ext = os.path.splitext(item)[1][1:]
    #Step6: Print result 
    print(f"File: {item} | Extension: {Ext}")
    #step7: New name
    New_name = f"file_{count}.{Ext}"
    #Step8: Renaming file
    os.rename(path, os.path.join(folder, New_name))
    #Step9: Displays New name
    print(f"New name:{New_name}")
    #Count name
    count += 1
print("🎯Total file:",count)
  
  