import csv  # Import CSV module for reading/writing CSV files

# Counters for missing values and duplicate rows
missing_count = 0
duplicate_count = 0

# Set to track unique rows (for duplicate detection)
rows_seen = set()

# Open the dirty CSV file
with open("data_dirty.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    
    # Read the header row separately
    header = next(reader)
    print("Header:", header)
    
    # Loop through each row in the CSV
    for row in reader:
        # Check for missing values (empty cells in the row)
        if "" in row:
            missing_count += 1
            print("Missing value:", row)
        
        # Convert row to a tuple so it can be added to a set
        row_tuple = tuple(row)
        
        # Check for duplicate rows
        if row_tuple in rows_seen:
            duplicate_count += 1
            print("Duplicate row:", row)
        else:
            rows_seen.add(row_tuple)  # Add unique row to the set

# Summary of missing and duplicate rows
print("Total missing values rows:", missing_count)
print("Total duplicates:", duplicate_count)

# Prepare clean data: header + unique rows
clean_rows = [header] + list(rows_seen)  # Note: order of rows may change because sets are unordered

# Save clean data to a new CSV file
with open("data_clean.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(clean_rows)

print("Clean CSV saved as data_clean.csv")