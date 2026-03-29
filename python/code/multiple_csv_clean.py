import pandas as pd
import glob
import os

def clean_csv(input_file, output_file, report_file):
    df = pd.read_csv(input_file, encoding="utf-8")
    
    report = {
        "original_rows": len(df),
        "missing_values": df.isna().sum().sum(),
        "duplicates_removed": df.duplicated().sum()
    }
    
    df.drop_duplicates(inplace=True)
    df.to_csv(output_file, index=False)
    
    with open(report_file, "w", encoding="utf-8") as f:
        for k,v in report.items():
            f.write(f"{k}: {v}\n")
            
# ✅ Automation twist: process all CSVs in folder
folder = "csv_folder"
for file in glob.glob(os.path.join(folder, "*.csv")):
    base = os.path.basename(file).replace(".csv", "")
    clean_csv(file, f"{folder}/{base}_cleaned.csv", f"{folder}/{base}_report.txt")