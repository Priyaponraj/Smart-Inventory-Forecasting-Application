# python test_models.py

from database.models import (
    Base,
    Product,
    Supplier,
    Inventory,
    Sale
)

print("SQLAlchemy Models Loaded Successfully!")

print("\nAvailable Tables:")

for table_name in Base.metadata.tables:
    print(table_name)

print("\nProduct Example:")

product = Product(
    product_id=111,
    product_name="Tablet",
    category="Electronics",
    price=25000
)

print("Product ID:", product.product_id)
print("Product Name:", product.product_name)
print("Price:", product.price)
