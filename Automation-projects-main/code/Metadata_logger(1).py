import time, os 

print("=" * 40)

folder ="./"

with open("log.txt", "w") as file_log:
    file_log.write("=" * 30 + "\n")
    file_log.write("=== File MetaData ===\n")
    file_log.write("=" * 30 + "\n")
    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)
        if os.path.isfile(file_path):
            info = os.stat(file)
            file_log.write(f"\n\nFile: {os.path.basename(file)} ")
            file_log.write(f"\nSize: {info.st_size} bytes")
            file_log.write(f"\nmodified: {time.ctime(info.st_mtime)}")

print("Files all finished")
