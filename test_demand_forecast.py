# python test_demand_forecast.py
import pandas as pd

from forecasting.demand_forecast import (
    forecast_all_products
)

# Load sample datasets
sales = pd.read_csv("data/sample/sales.csv")

products = pd.read_csv("data/sample/products.csv")

# Generate 7-day forecast
forecast = forecast_all_products(
    sales_df=sales,
    products_df=products,
    days=7
)

print("\nDEMAND FORECAST")
print(forecast)

print("\nTOTAL PREDICTED DEMAND")

print(
    forecast.groupby("product_id")[
        "predicted_demand"
    ].sum()
)

print("\nFORECAST COMPLETED")
