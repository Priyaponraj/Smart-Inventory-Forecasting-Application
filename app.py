#  python -m streamlit run app.py



import streamlit as st
import sys
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT SETUP
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

st.set_page_config(
    page_title="InsightMate AI",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# 2. HOME PAGE
# --------------------------------------------------

st.title("📦 InsightMate AI")

st.subheader(
    "Smart Inventory & Demand Forecasting System"
)

st.write(
    """
    An AI-powered inventory analytics platform designed to:

    - Predict future product demand.
    - Identify stockout risks.
    - Recommend inventory reorder quantities.
    - Calculate safety stock.
    - Detect slow-moving inventory.
    - Generate AI-powered business insights.
    """
)

# --------------------------------------------------
# 3. SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("📦 InsightMate AI")

    st.caption("Smart Inventory Management Platform")

    st.divider()

    st.markdown("### 🧭 Navigation")

    st.info(
        "Choose a page from the navigation menu above."
    )

    st.divider()

    st.caption("Version 1.0.0")

# --------------------------------------------------
# 4. HOME PAGE OVERVIEW
# --------------------------------------------------

st.divider()

st.header("Welcome to InsightMate AI")

st.write(
    "Use the navigation menu in the sidebar to explore "
    "inventory analytics, forecasting, AI assistance and reports."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Products", "10")

with col2:
    st.metric("Low Stock Products", "6")

with col3:
    st.metric("Sales Records", "1,626")

# --------------------------------------------------
# 5. PROJECT MODULES
# --------------------------------------------------

st.divider()

st.header("🚀 Available Modules")

module_col1, module_col2 = st.columns(2)

with module_col1:
    st.markdown(
        """
        **📊 Inventory Analytics**

        Analyze product stock, categories and sales.

        **📈 Demand Forecasting**

        Predict future product demand.

        **🚨 Stockout Prediction**

        Identify products at risk of stockouts.

        **📦 Reorder Recommendations**

        Calculate suggested reorder quantities.
        """
    )

with module_col2:
    st.markdown(
        """
        **🤖 AI Assistant**

        Ask questions about inventory and sales.

        **📄 Reports**

        Generate business reports and download PDF/CSV files.

        **⚙️ Settings**

        Manage application configuration and connections.
        """
    )

# --------------------------------------------------
# 6. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "InsightMate AI | Smart Inventory Forecasting | Python + Streamlit + ML + Groq"
)
