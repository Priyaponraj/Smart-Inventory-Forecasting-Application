# python test_profiler.py

import pandas as pd

from modules.data_profiler import profile_dataset

df = pd.DataFrame({
    "product_id": [101, 102, 103, 104],
    "product_name": [
        "Laptop", "Mouse", "Keyboard", "Monitor"
    ],
    "category": [
        "Electronics", "Electronics",
        "Electronics", "Electronics"
    ],
    "price": [55000, 800, 1500, 12000],
    "current_stock": [5, 20, 40, 8]
})

profile = profile_dataset(df, "Products")

print("\nBASIC INFORMATION")
print(profile["basic_info"])

print("\nCOLUMN PROFILE")
print(profile["column_profile"])

print("\nNUMERIC SUMMARY")
print(profile["numeric_summary"])

print("\nCATEGORICAL SUMMARY")
print(profile["categorical_summary"])
