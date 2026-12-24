
from database.inventory_repository import (
    import_sample_data,
    get_all_products,
    get_product_by_id,
    update_stock
)


# 1. Import CSV files into MySQL
print("\nIMPORTING DATASETS")

result = import_sample_data()

print(result)


# 2. Retrieve all products
print("\nALL PRODUCTS")

products = get_all_products()

for product in products:
    print(product)


# 3. Retrieve one product
print("\nSEARCH PRODUCT")

product = get_product_by_id(101)

print(product)


# 4. Update inventory stock
print("\nUPDATE STOCK")

message = update_stock(101, 25)

print(message)
