# python test_validator.py


import pandas as pd

from modules.data_validator import validate_datasets

datasets = {
    "products": pd.DataFrame({
        "product_id": [101, 102],
        "product_name": ["Laptop", "Mouse"],
        "category": ["Electronics", "Electronics"],
        "price": [55000, 800]
    }),

    "sales": pd.DataFrame({
        "order_id": [1, 2],
        "product_id": [101, 102],
        "sale_date": ["2026-11-01", "2026-11-02"],
        "quantity": [2, 10]
    }),

    "inventory": pd.DataFrame({
        "product_id": [101, 102],
        "current_stock": [5, 8],
        "reorder_level": [10, 15],
        "supplier_id": [201, 202],
        "lead_time_days": [7, 3]
    }),

    "suppliers": pd.DataFrame({
        "supplier_id": [201, 202],
        "supplier_name": ["TechSupply", "ElectroWorld"],
        "contact_email": [
            "tech@example.com",
            "electro@example.com"
        ],
        "city": ["Chennai", "Bengaluru"]
    })
}

report = validate_datasets(datasets)

for name, result in report.items():
    print(f"\n{name.upper()}")
    print("Status:", result["status"])
    print("Rows:", result["row_count"])
    print("Issues:", result["issues"])
