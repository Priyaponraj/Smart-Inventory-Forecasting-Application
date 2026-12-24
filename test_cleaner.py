# python test_cleaner.py

import pandas as pd
from modules.data_cleaner import clean_dataset

df = pd.DataFrame({
    "Product Name": ["Laptop", "Mouse", "Laptop"],
    "Price": [50000, None, 50000],
    "Category": ["Electronics", "Electronics", "Electronics"]
})

cleaned_df, report = clean_dataset(df)

print("CLEANED DATA:")
print(cleaned_df)

print("\nCLEANING REPORT:")
print(report)