# python test_feature_engineering.py


import pandas as pd

from forecasting.feature_engineering import (
    create_daily_sales,
    create_features,
    prepare_forecasting_data
)

# Load sample datasets
sales = pd.read_csv("data/sample/sales.csv")

products = pd.read_csv("data/sample/products.csv")

# Step 1: Convert transactions into daily sales
daily = create_daily_sales(
    sales,
    products
)

print("\nDAILY SALES")
print(daily.head(10))

# Step 2: Create forecasting features
features = create_features(daily)

print("\nFORECASTING FEATURES")
print(features.head(15))

# Step 3: Check feature columns
print("\nFEATURE COLUMNS")
print(features.columns.tolist())

# Step 4: Check final dataset size
print("\nDATASET SHAPE")
print(features.shape)

print("\nTEST COMPLETED")
