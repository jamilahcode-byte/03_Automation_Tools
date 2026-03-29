# Step 1: import modules
import pandas as pd
import numpy as np

# Step 2: read CSV
df = pd.read_csv("before.csv")

# Step 3: clean column names
df.columns = df.columns.str.strip().str.title()

# Step 4: replace empty strings with NaN & drop empty rows
df = df.replace(r"^\s*$", np.nan, regex=True)
df = df.dropna(how="all")

df = df.fillna({"Email": "no_email@example.com"})

# Step 5: clean text columns (exclude Email)
for column in df.select_dtypes(include="object").columns:
    if column != "Email":
        df[column] = df[column].str.strip().str.title()

# Step 6: normalize email safely (no astype)
df["Email"] = df["Email"].str.strip().str.lower()


# Step 7: remove duplicates
df = df.drop_duplicates(subset=["Name", "Phone"])

# Step 8: fill missing values
df = df.fillna({"Phone": "000-000"})

# Step 9: save cleaned CSV
df.to_csv("after.csv", index=False)

# Step 10: display final cleaned data
print("Cleaned rows:\n", df)