import os
import logging
logging.basicConfig(level=logging.INFO)
logging.info("=" * 30)
logging.info("=== MOVING MULTIPLE FILES ===")
logging.info("=" * 30)

src_folder = input("Enter folder path: ")
dst_folder = input("Enter folder destination to it: ")

if not os.path.exists(dst_folder):
    os.makedirs(dst_folder)
    logging.info(f"Created folder {dst_folder} automatically")

try:
    for filename in os.listdir(src_folder):
      file_path = os.path.join(src_folder, filename)
      if os.path.isfile(file_path) and filename.endswith(".csv"):
        dst_path = os.path.join(dst_folder, filename)
        #moving file to another folder
        os.rename(file_path, dst_path)
        logging.info(f"Move file {filename} -> {dst_path}")
except FileNotFoundError:
  logging.error("File not found in folder path")
except PermissionError:
  logging.error("File access not permission")
else:
  logging.info("The file moving all finished.")