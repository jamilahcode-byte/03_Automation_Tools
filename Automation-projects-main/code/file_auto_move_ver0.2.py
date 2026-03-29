import os, shutil

# Step 1: Create folder
folder = "Work"

os.makedirs(folder, exist_ok=True)

# Step 2: Create and write file
filename = "demo.txt"
with open(filename, "w") as file:
    file.write("Hello KalidCode, Welcome to website!")

# Step 3: Move file using cross-platform path
dest_path = os.path.join(folder, filename)
shutil.move(filename, dest_path)

print("Automation done ✅")