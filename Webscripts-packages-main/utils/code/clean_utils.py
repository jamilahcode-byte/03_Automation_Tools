import pandas as pd


# Remove duplicate rows
def remove_duplicates(df):
    df = df.drop_duplicates()
    return df


# Remove empty rows
def remove_empty(df):
    df = df.dropna()
    return df


# Clean text fields (strip spaces)
def clean_text(df, columns):
    for col in columns:
        df[col] = df[col].astype(str).str.strip()
    return df


# Full cleaning pipeline
def clean_data(data):
    df = pd.DataFrame(data)

    # remove duplicates
    df = remove_duplicates(df)

    # remove empty rows
    df = remove_empty(df)

    # clean text
    df = clean_text(df, ["Product Name", "Product Link"])

    return df