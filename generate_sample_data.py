
import pandas as pd
import numpy as np
import os

# Reproducible sample data
np.random.seed(42)

DATA_DIR = "data/sample"

os.makedirs(DATA_DIR, exist_ok=True)

# Load existing products
products = pd.read_csv(
    os.path.join(DATA_DIR, "products.csv")
)

product_ids = products["product_id"].tolist()

# Generate 180 days of sales history
dates = pd.date_range(
    start="2026-01-01",
    periods=180,
    freq="D"
)

sales_records = []

order_id = 1

for product_index, product_id in enumerate(product_ids):

    # Different average demand for each product
    base_demand = 5 + product_index * 2

    for day_index, date in enumerate(dates):

        # Weekend demand variation
        weekend_factor = (
            1.3 if date.dayofweek >= 5 else 1.0
        )

        # Small trend and random variation
        trend = 1 + (day_index / 180) * 0.15

        quantity = (
            base_demand
            * weekend_factor
            * trend
            + np.random.normal(0, 2)
        )

        quantity = max(0, int(round(quantity)))

        # Some days have no sales
        if np.random.random() < 0.08:
            quantity = 0

        if quantity > 0:
            sales_records.append({
                "order_id": order_id,
                "product_id": product_id,
                "sale_date": date,
                "quantity": quantity
            })

            order_id += 1

sales_df = pd.DataFrame(sales_records)

sales_df.to_csv(
    os.path.join(DATA_DIR, "sales.csv"),
    index=False
)

print("Sample sales dataset generated!")
print("Total sales records:", len(sales_df))
print("Number of products:", len(product_ids))
print("Date range:", dates.min(), "to", dates.max())

print("\nSales preview:")
print(sales_df.head())
