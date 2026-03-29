#combo project: Task Automation 

#step 1:variable store
total_task = 5
completed = 0

#step 2: list of tasks
tasks = ["Download file", "clean data", "music", "sending email", "proccess pdf"]

#step 3: Dictionaries for task statis
task_status = {
  "Download file": "pending",
  "clean data": "pending",
  "music": "pending",
  "sending email": "pending",
  "proccess pdf": "pending"
}

#stop 4: Automation updating task 
for task in tasks:
  if task == "Download file":
    task_status[task] = "done"
    completed += 1
  elif task == "clean data":
    task_status[task] = "done"
    completed += 1
  elif task == "sending email":
    task_status[task] = "done"
    completed += 1
  elif task == "proccess pdf":
    task_status[task] = "done"
    completed += 1
  else:
    task_status[task] = "fail"
    
#step 5: uses booleans for condition
all_done = completed == total_task

#step 6:build a string report
print("Automation Report")
print("_" * 20)

for task, status in task_status.items():
  print(f"{task} -> {status}")
  
print("\nsummary:")
print(f"completed: {completed}/{total_task}")
print("all tasks done?", all_done)
  