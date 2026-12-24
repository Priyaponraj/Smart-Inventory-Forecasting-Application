
import pandas as pd

from forecasting.feature_engineering import (
    create_daily_sales,
    create_features
)

from forecasting.model_training import (
    prepare_training_data,
    split_time_series_data,
    train_model
)

from forecasting.model_evaluation import (
    evaluate_forecasting_model
)


# Step 1: Load datasets
sales = pd.read_csv("data/sample/sales.csv")
products = pd.read_csv("data/sample/products.csv")

# Step 2: Create daily sales
daily = create_daily_sales(
    sales,
    products
)

# Step 3: Create forecasting features
features = create_features(daily)

# Step 4: Prepare training data
X, y, df = prepare_training_data(features)

# Step 5: Split data chronologically
X_train, X_test, y_train, y_test = (
    split_time_series_data(
        X,
        y,
        df,
        test_size=0.2
    )
)

# Step 6: Train model
model = train_model(
    X_train,
    y_train
)

# Step 7: Evaluate model
result = evaluate_forecasting_model(
    model,
    X_test,
    y_test,
    #dates=df.loc[X_test.index, "sale_date"]
    dates=df.loc[X_test.index, "sale_date"].reset_index(drop=True)
)

# Step 8: Display metrics
print("\nMODEL EVALUATION RESULTS")

for metric, value in result["metrics"].items():
    print(f"{metric}: {value}")

# Step 9: Display actual vs predicted
print("\nACTUAL VS PREDICTED SALES")

print(result["comparison"].head(15))

# Step 10: Save comparison
result["comparison"].to_csv(
    "data/processed/model_predictions.csv",
    index=False
)

print("\nComparison saved successfully!")

print("\nMODEL EVALUATION COMPLETED")
