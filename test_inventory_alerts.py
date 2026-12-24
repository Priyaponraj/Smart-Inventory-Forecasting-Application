
import os
import pandas as pd

from inventory.inventory_alerts import generate_inventory_alerts
from inventory.slow_moving import analyze_slow_moving_inventory


# Load sample datasets
inventory = pd.read_csv("data/sample/inventory.csv")
sales = pd.read_csv("data/sample/sales.csv")
products = pd.read_csv("data/sample/products.csv")


# Generate slow-moving analysis
slow_moving = analyze_slow_moving_inventory(
    sales_df=sales,
    inventory_df=inventory,
    products_df=products,
    lookback_days=30
)


# Example reorder recommendations for testing
reorder = pd.DataFrame({
    "product_id": inventory["product_id"],
    "reorder_status": [
        "Reorder Now",
        "Reorder Recommended",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock",
        "Sufficient Stock"
    ],
    "reorder_quantity": [20, 15, 0, 0, 0, 0, 0, 0, 0, 0]
})


# Example stockout-risk results
stockout = pd.DataFrame({
    "product_id": inventory["product_id"],
    "risk_level": [
        "Critical",
        "High",
        "Low",
        "Medium",
        "Low",
        "Low",
        "Low",
        "Low",
        "High",
        "Low"
    ]
})


# Generate alerts
alerts = generate_inventory_alerts(
    inventory_df=inventory,
    reorder_df=reorder,
    stockout_df=stockout,
    slow_moving_df=slow_moving
)


print("\nINVENTORY ALERT REPORT")
print("=" * 90)

if alerts.empty:
    print("No inventory alerts found.")
else:
    print(alerts.to_string(index=False))


# Alert summary
print("\nALERT SUMMARY")
print("=" * 40)

if not alerts.empty:
    print("\nBy Severity:")
    print(alerts["severity"].value_counts().to_string())

    print("\nBy Alert Type:")
    print(alerts["alert_type"].value_counts().to_string())


# Save report
os.makedirs("data/processed", exist_ok=True)

alerts.to_csv(
    "data/processed/inventory_alerts.csv",
    index=False
)

print("\nAlerts saved to:")
print("data/processed/inventory_alerts.csv")

print("\nINVENTORY ALERTS TEST COMPLETED")
