
import pandas as pd

from inventory.reorder_engine import (
    calculate_reorder_quantity,
    generate_reorder_recommendations
)

# Test individual reorder calculation
quantity = calculate_reorder_quantity(
    current_stock=20,
    lead_time_demand=30,
    safety_stock=10
)

print("Individual reorder quantity:", quantity)

# Sample inventory
inventory = pd.DataFrame([
    {
        "product_id": 101,
        "current_stock": 20,
        "lead_time_days": 3,
        "reorder_level": 15
    },
    {
        "product_id": 102,
        "current_stock": 100,
        "lead_time_days": 2,
        "reorder_level": 20
    }
])

# Sample forecast
forecast = pd.DataFrame([
    {
        "product_id": 101,
        "sale_date": date,
        "predicted_demand": 10
    }
    for date in pd.date_range(
        "2026-07-01",
        periods=5
    )
] + [
    {
        "product_id": 102,
        "sale_date": date,
        "predicted_demand": 5
    }
    for date in pd.date_range(
        "2026-07-01",
        periods=5
    )
])

# Generate recommendations
recommendations = generate_reorder_recommendations(
    inventory,
    forecast
)

print("\nREORDER RECOMMENDATIONS")
print(recommendations.to_string(index=False))

print("\nREORDER ENGINE TEST COMPLETED")
