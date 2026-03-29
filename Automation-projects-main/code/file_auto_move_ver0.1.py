#Step1 import module 
import os, shutil
#Step2 create folder for file 
os.mkdir("Work")
#Step3 create & write file
with open("demo.txt", "w") as file:
  file.write("Hello kalidcode, Welcome to website ")
#Step4 move file to folder 
shutil.move("demo.txt", "Work/demo. txt")
print("Automation done")