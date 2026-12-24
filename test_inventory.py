# python test_inventory.py


import pandas as pd

from modules.inventory_analyzer import analyze_inventory


products = pd.read_csv("data/sample/products.csv")
inventory = pd.read_csv("data/sample/inventory.csv")
sales = pd.read_csv("data/sample/sales.csv")


result = analyze_inventory(
    products,
    inventory,
    sales
)


print("\n===== INVENTORY DASHBOARD =====")

print("Total Products:", result["total_products"])

print("Total Stock:", result["total_stock"])

print(
    "Inventory Value:",
    result["total_inventory_value"]
)

print("Low Stock Products:", result["low_stock_count"])

print("Out of Stock Products:", result["out_of_stock_count"])

print("Total Sales Quantity:", result["total_sales_quantity"])


print("\n===== STOCK DETAILS =====")
print(result["stock_details"].to_string(index=False))


print("\n===== CATEGORY SUMMARY =====")
print(result["category_summary"].to_string(index=False))


print("\n===== BEST SELLING PRODUCTS =====")
print(result["best_selling_products"].to_string(index=False))
