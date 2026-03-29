#mini project: list

files = ["report1.txt", "report2.txt", "report3.txt"]

print("Starting file automation...")
print("Total files:", len(files))

for index, file in enumerate(files, 1):
  print(f"proccessing {index}/{len(files)}: {file} ")
print("Automation finished successfull!")