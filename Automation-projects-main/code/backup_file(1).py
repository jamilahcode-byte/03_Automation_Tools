from datetime import datetime 
import os 
import shutil 

src = "projects_Automation"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup = f"bsckup_my_work_{timestamp}"

os.makedirs(backup, exist_ok=True)

for file in os.listdir(src):
  src_path = os.path.join(src, file)
  if os.path.isfile(src_path):
    shutil.copy2(src_path, backup)
    print("bqckup copy Successfully")