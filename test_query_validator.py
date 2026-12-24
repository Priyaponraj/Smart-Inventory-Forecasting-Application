# python test_query_validator.py


from database.query_validator import validate_sql_query


test_queries = [
    # 1. Valid SELECT
    "SELECT * FROM products",

    # 2. Valid WHERE
    "SELECT * FROM inventory WHERE current_stock < 10",

    # 3. Invalid DELETE
    "DELETE FROM products WHERE product_id = 101",

    # 4. Invalid DROP
    "DROP TABLE products",

    # 5. Invalid table
    "SELECT * FROM employee",

    # 6. Multiple statements
    "SELECT * FROM products; DELETE FROM products",

    # 7. Dangerous function
    "SELECT SLEEP(10) FROM products",

    # 8. Excessive row limit
    "SELECT * FROM sales LIMIT 10000"
]


for sql in test_queries:

    result = validate_sql_query(sql)

    print("\nOriginal SQL:", sql)
    print("Valid:", result["valid"])
    print("Message:", result["message"])
    print("Safe SQL:", result["query"])
    print("-" * 60)
