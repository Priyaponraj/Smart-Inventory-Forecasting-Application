
import pandas as pd

from forecasting.feature_engineering import (
    create_daily_sales,
    create_features
)

from forecasting.model_tuning import (
    tune_random_forest,
    train_tuned_model
)

from forecasting.model_training import save_model


# Step 1: Load datasets
sales = pd.read_csv("data/sample/sales.csv")
products = pd.read_csv("data/sample/products.csv")

# Step 2: Create daily sales
daily = create_daily_sales(
    sales,
    products
)

# Step 3: Create features
features = create_features(daily)

# Step 4: Tune model
print("\nSTARTING OPTUNA HYPERPARAMETER TUNING")

result = tune_random_forest(
    features,
    n_trials=20
)

print("\nBEST PARAMETERS")
print(result["best_parameters"])

print("\nBEST MAE")
print(result["best_mae"])

# Step 5: Train tuned model
tuned_model = train_tuned_model(
    features,
    result["best_parameters"]
)

# Step 6: Save tuned model
model_path = save_model(
    tuned_model,
    "models/tuned_demand_model.pkl"
)

print("\nTUNED MODEL SAVED")
print(model_path)

print("\nMODEL TUNING COMPLETED")
