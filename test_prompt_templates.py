
import pandas as pd

from ai.prompt_templates import (
    create_inventory_insights_prompt,
    create_forecast_analysis_prompt,
    create_reorder_analysis_prompt,
    create_stockout_analysis_prompt,
    create_inventory_question_prompt
)


# Sample inventory data
inventory = pd.DataFrame({
    "product_id": [101, 102, 103],
    "product_name": ["Laptop", "Mouse", "Keyboard"],
    "current_stock": [5, 8, 40],
    "inventory_status": [
        "Low Stock",
        "Low Stock",
        "Healthy"
    ]
})

# Sample forecast data
forecast = {
    "Laptop": {"next_7_days": 35},
    "Mouse": {"next_7_days": 20},
    "Keyboard": {"next_7_days": 15}
}

# Sample reorder data
reorder = {
    "Laptop": {"reorder_quantity": 30},
    "Mouse": {"reorder_quantity": 15}
}

# Sample stockout data
stockout = {
    "Laptop": {"risk_level": "Critical"},
    "Mouse": {"risk_level": "High"},
    "Keyboard": {"risk_level": "Low"}
}


print("\nPROMPT TEMPLATE TEST")
print("=" * 50)


# Test 1: Inventory insights
prompt1 = create_inventory_insights_prompt(
    inventory_summary={"total_products": 3},
    product_summary=inventory,
    alerts_summary={"critical_alerts": 1}
)

assert "Overall Inventory Performance" in prompt1
print("1. Inventory insights prompt: PASSED")


# Test 2: Forecast analysis
prompt2 = create_forecast_analysis_prompt(forecast)

assert "demand forecasting" in prompt2.lower()
print("2. Forecast analysis prompt: PASSED")


# Test 3: Reorder analysis
prompt3 = create_reorder_analysis_prompt(reorder)

assert "reorder recommendations" in prompt3.lower()
print("3. Reorder analysis prompt: PASSED")


# Test 4: Stockout analysis
prompt4 = create_stockout_analysis_prompt(stockout)

assert "stockout risk" in prompt4.lower()
print("4. Stockout analysis prompt: PASSED")


# Test 5: AI assistant question
prompt5 = create_inventory_question_prompt(
    question="Which product needs immediate reordering?",
    inventory_context=inventory
)

assert "Which product needs immediate reordering?" in prompt5
print("5. Inventory question prompt: PASSED")


# Test 6: Empty question validation
try:
    create_inventory_question_prompt("", inventory)
    raise AssertionError("Empty question should be rejected.")
except ValueError:
    print("6. Empty question validation: PASSED")


print("\nALL PROMPT TEMPLATE TESTS PASSED")
