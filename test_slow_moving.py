
import os
import pandas as pd

from inventory.slow_moving import analyze_slow_moving_inventory


# Load sample datasets
sales = pd.read_csv("data/sample/sales.csv")
inventory = pd.read_csv("data/sample/inventory.csv")
products = pd.read_csv("data/sample/products.csv")


# Run slow-moving inventory analysis
results = analyze_slow_moving_inventory(
    sales_df=sales,
    inventory_df=inventory,
    products_df=products,
    lookback_days=30,
    slow_moving_daily_sales_threshold=1.0,
    dead_stock_days=30
)


print("\nSLOW-MOVING INVENTORY ANALYSIS")
print("=" * 80)

print(results.to_string(index=False))


# Display status summary
print("\nINVENTORY STATUS SUMMARY")
print("=" * 40)

print(
    results["inventory_status"]
    .value_counts()
    .to_string()
)


# Save results
os.makedirs("data/processed", exist_ok=True)

results.to_csv(
    "data/processed/slow_moving_inventory.csv",
    index=False
)

print("\nResults saved to:")
print("data/processed/slow_moving_inventory.csv")

print("\nSLOW-MOVING INVENTORY TEST COMPLETED")
