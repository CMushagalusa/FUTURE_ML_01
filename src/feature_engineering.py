import pandas as pd


def create_time_features(df):
df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year
df['DayOfWeek'] = df['Order Date'].dt.dayofweek
df['Quarter'] = df['Order Date'].dt.quarter
return df


def create_lag_features(df, lag_months=[1,3,6]):
for lag in lag_months:
df[f'Sales_Lag_{lag}'] = df['Sales'].shift(lag)
return df


def aggregate_monthly_sales(df):
df_monthly = df.groupby(['Year', 'Month']).agg({'Sales':'sum'}).reset_index()
df_monthly['Date'] = pd.to_datetime(df_monthly['Year'].astype(str) + '-' + df_monthly['Month'].astype(str) + '-01')
return df_monthly[['Date', 'Sales']]