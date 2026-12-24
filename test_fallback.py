
import pandas as pd

from ai.fallback_engine import (
    generate_inventory_fallback,
    format_fallback_report
)


# Sample inventory
inventory = pd.read_csv("data/sample/inventory.csv")

# Example reorder data
reorder = pd.DataFrame({
    "product_id": [101, 102, 103],
    "reorder_status": [
        "Reorder Now",
        "Reorder Recommended",
        "Sufficient Stock"
    ]
})

# Example stockout data
stockout = pd.DataFrame({
    "product_id": [101, 102, 103],
    "risk_level": [
        "Critical",
        "High",
        "Low"
    ]
})

# Example slow-moving data
slow_moving = pd.DataFrame({
    "product_id": [101, 102, 103],
    "inventory_status": [
        "Healthy",
        "Dead Stock",
        "Slow Moving"
    ]
})


print("\nFALLBACK ENGINE TEST")
print("=" * 50)

# Generate report
report = generate_inventory_fallback(
    inventory_df=inventory,
    reorder_df=reorder,
    stockout_df=stockout,
    slow_moving_df=slow_moving
)

# Print report
print(format_fallback_report(report))


# Basic validation
assert report["total_products"] == len(inventory)
assert report["total_stock_units"] >= 0
assert report["high_stockout_risk_products"] == 2
assert report["dead_stock_products"] == 1
assert report["slow_moving_products"] == 1

print("\nALL FALLBACK ENGINE TESTS PASSED")
