import csv
import os

#list files reading 
files = ["sale1.csv", "sale2.csv", "sale3.csv"]

all_data = []

for file in files:
   if os.path.exists(file):
        with open(file, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader: 
                all_data.append(row)
   else:
        print(f"Warning: {fil} I'd missing")
        
        
        
for data in all_data:
    print(data)