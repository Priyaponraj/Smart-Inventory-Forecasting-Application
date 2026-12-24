# python test_sql_executor.py

from dotenv import load_dotenv

from database.secure_sql_executor import execute_safe_query

load_dotenv()

# Test 1: Get all products
query1 = """
SELECT product_id, product_name, price
FROM products
"""

result1 = execute_safe_query(query1)

print("\nTEST 1: PRODUCTS")

print("Success:", result1["success"])
print("Rows:", result1["rows"])
print(result1["data"])
print("Message:", result1["message"])


# Test 2: Find low-stock products
query2 = """
SELECT product_id, current_stock, reorder_level
FROM inventory
WHERE current_stock <= reorder_level
"""

result2 = execute_safe_query(query2)

print("\nTEST 2: LOW STOCK")

print("Success:", result2["success"])
print(result2["data"])


# Test 3: Try an unsafe DELETE query
query3 = """
DELETE FROM products WHERE product_id = 101
"""

result3 = execute_safe_query(query3)

print("\nTEST 3: UNSAFE QUERY")

print("Success:", result3["success"])
print("Message:", result3["message"])
