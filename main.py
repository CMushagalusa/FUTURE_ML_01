from src.data_processing import load_data, clean_data, save_cleaned_data
from src.feature_engineering import create_time_features, aggregate_monthly_sales
from src.model_training import train_prophet, forecast_future
import os


# Load & clean data
data_path = os.path.join('data', 'raw', 'sales_data.csv')
df = load_data(data_path)
df = clean_data(df)


# Feature engineering
df = create_time_features(df)
monthly_df = aggregate_monthly_sales(df)


# Train model & forecast
model = train_prophet(monthly_df)
forecast = forecast_future(model, periods=12)


# Save processed and forecasted data
processed_path = os.path.join('data', 'processed', 'sales_cleaned.csv')
monthly_df.to_csv(processed_path, index=False)
forecast.to_csv(os.path.join('data', 'processed', 'sales_forecast.csv'), index=False)


print("Pipeline executed successfully. Data ready for Power BI dashboard!")