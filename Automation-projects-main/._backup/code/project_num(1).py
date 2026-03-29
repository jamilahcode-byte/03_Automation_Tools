import time 

#Number of files process
file_count = 5
delay = 1.5

print('Starting automation...')

for i in range(1, file_count + 1):
  print(f"proccessing file {i} of {file_count}")
  time.sleep(delay)
print("All files processed successfully!")