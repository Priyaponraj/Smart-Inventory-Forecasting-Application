
import pandas as pd

from utils.helpers import (
    create_required_directories,
    safe_float,
    safe_int,
    format_number,
    format_currency,
    format_percentage,
    safe_divide,
    is_supported_file,
    validate_required_columns,
    generate_timestamped_filename
)


create_required_directories()

print("HELPER FUNCTIONS TEST")
print("=" * 45)

print("Safe Float:", safe_float("25.5"))
print("Safe Integer:", safe_int("100"))
print("Number:", format_number(26691))
print("Currency:", format_currency(250000))
print("Percentage:", format_percentage(95))
print("Division:", safe_divide(100, 5))
print("Zero Division:", safe_divide(100, 0))
print("CSV Supported:", is_supported_file("sales.csv"))
print("PDF Supported:", is_supported_file("report.pdf"))

df = pd.DataFrame({
    "product_id": [101, 102],
    "quantity": [10, 20]
})

result = validate_required_columns(
    df,
    ["product_id", "quantity"]
)

print("Column Validation:", result)

print(
    "Filename:",
    generate_timestamped_filename("inventory_report")
)

assert safe_float("invalid") == 0
assert safe_int("100") == 100
assert safe_divide(100, 5) == 20
assert safe_divide(100, 0) == 0
assert is_supported_file("sales.csv")
assert not is_supported_file("report.pdf")
assert result["valid"]

print("\nALL HELPER FUNCTIONS TESTS PASSED")
