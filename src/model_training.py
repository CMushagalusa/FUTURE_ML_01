from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np


def train_prophet(df):
prophet_df = df.rename(columns={'Date':'ds', 'Sales':'y'})
model = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
model.fit(prophet_df)
return model


def forecast_future(model, periods=12):
future = model.make_future_dataframe(periods=periods, freq='M')
forecast = model.predict(future)
return forecast


def evaluate_forecast(actual, predicted):
mae = mean_absolute_error(actual, predicted)
rmse = np.sqrt(mean_squared_error(actual, predicted))
return mae, rmse