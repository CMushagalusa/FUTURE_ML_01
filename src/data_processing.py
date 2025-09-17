import pandas as pd


def load_data(filepath):
df = pd.read_csv(filepath, parse_dates=['Order Date', 'Ship Date'])
return df


def clean_data(df):
df = df.drop_duplicates()
df['Sales'] = df['Sales'].fillna(0)
df['Quantity'] = df['Quantity'].fillna(0)
df['Profit'] = df['Profit'].fillna(0)
df['Category'] = df['Category'].astype(str)
df['Sub-Category'] = df['Sub-Category'].astype(str)
df['Order Date'] = pd.to_datetime(df['Order Date'])
return df


def save_cleaned_data(df, filepath):
df.to_csv(filepath, index=False)