
import pandas as pd

from inventory.safety_stock import (
    calculate_safety_stock,
    calculate_all_safety_stocks
)

# Test individual calculation
demand = [10, 12, 8, 15, 11, 9, 14]

safety_stock = calculate_safety_stock(
    daily_demand=demand,
    lead_time_days=5,
    service_level=0.95
)

print("Individual safety stock:", safety_stock)

# Load project datasets
sales = pd.read_csv("data/sample/sales.csv")
inventory = pd.read_csv("data/sample/inventory.csv")

# Calculate safety stock for all products
results = calculate_all_safety_stocks(
    daily_sales_df=sales,
    inventory_df=inventory,
    service_level=0.95
)

print("\nSAFETY STOCK RESULTS")

print(results.to_string(index=False))

# Save results
results.to_csv(
    "data/processed/safety_stock_results.csv",
    index=False
)

print("\nSafety stock results saved!")
print("\nSAFETY STOCK TEST COMPLETED")
