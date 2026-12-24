
import os
import pandas as pd

from reports.report_builder import build_inventory_report
from reports.pdf_generator import generate_inventory_pdf


inventory = pd.read_csv("data/sample/inventory.csv")
sales = pd.read_csv("data/sample/sales.csv")

report = build_inventory_report(
    inventory_df=inventory,
    sales_df=sales
)

pdf_path = generate_inventory_pdf(report)

print("\nPDF GENERATOR TEST")
print("=" * 40)
print("PDF generated:", pdf_path)
print("File exists:", os.path.exists(pdf_path))

if os.path.exists(pdf_path):
    print("File size:", os.path.getsize(pdf_path), "bytes")

    assert os.path.getsize(pdf_path) > 0
    print("\nPDF GENERATOR TEST PASSED")
else:
    raise FileNotFoundError("PDF was not generated.")
