#python test_model_training.py

import pandas as pd

from forecasting.feature_engineering import (
    create_daily_sales,
    create_features
)

from forecasting.model_training import (
    run_training_pipeline,
    load_model
)

# Load data
sales = pd.read_csv("data/sample/sales.csv")
products = pd.read_csv("data/sample/products.csv")

# Create daily sales
daily = create_daily_sales(
    sales,
    products
)

# Create ML features
features = create_features(daily)

# Train model
result = run_training_pipeline(features)

print("\nMODEL TRAINING RESULTS")

print("Training rows:", result["training_rows"])
print("Testing rows:", result["testing_rows"])

print("\nMODEL METRICS")

for metric, value in result["metrics"].items():
    print(metric, ":", value)

print("\nMODEL SAVED AT:")
print(result["model_path"])

# Load saved model
loaded_model = load_model()

print("\nMODEL LOADED SUCCESSFULLY")
