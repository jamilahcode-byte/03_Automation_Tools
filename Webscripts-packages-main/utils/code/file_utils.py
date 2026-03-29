import pandas as pd

def save_data(data, csv_path, excel_path):
    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False)
    df.to_excel(excel_path, index=False)