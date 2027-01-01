# python -m streamlit run app.py
from pathlib import Path
import sys
import streamlit as st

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
    initial_sidebar_state="expanded",
)

MODULE_SPECS = [
    ("home", "Home", "🏠", None, "Overview, KPIs, and quick access to all modules."),
    ("inventory", "Inventory Analytics", "📊", "pages/1_Inventory_Analytics.py", "Analyze product stock, categories, and sales."),
    ("forecasting", "Demand Forecasting", "📈", "pages/2_Demand_Forecasting.py", "Predict future product demand."),
    ("stockout", "Stockout Prediction", "🚨", "pages/3_Stockout_Prediction.py", "Identify products at risk of stockouts."),
    ("reorder", "Reorder Recommendations", "📦", "pages/4_Reorder_Recommendations.py", "Calculate suggested reorder quantities."),
    ("assistant", "AI Assistant", "🤖", "pages/5_AI_Assistant.py", "Ask questions about inventory and sales."),
    ("reports", "Reports", "📄", "pages/6_Reports.py", "Generate business reports and download PDF/CSV files."),
    ("settings", "Settings", "⚙️", "pages/7_Settings.py", "Manage application configuration and connections."),
]


def _render_missing_page(title: str, rel_path: str, description: str) -> None:
    st.title(title)
    st.caption(description)
    st.warning(f"Page file `{rel_path}` was not found in `{PROJECT_ROOT}`.")
    st.markdown(
        "Create the file in your repository under `pages/` and add its Streamlit UI "
        "(for example, `st.header(...)`, data loaders, charts, or Groq calls)."
    )


def home_page() -> None:
    st.title("📦 InsightMate AI")
    st.subheader("Smart Inventory & Demand Forecasting System")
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

    st.divider()
    st.header("Welcome to InsightMate AI")
    st.write(
        "Use the navigation menu in the sidebar or click a module below to explore "
        "inventory analytics, forecasting, AI assistance, and reports."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Products", "10")
    with col2:
        st.metric("Low Stock Products", "6")
    with col3:
        st.metric("Sales Records", "1,626")

    st.divider()
    st.header("🚀 Available Modules")

    modules_only = MODULE_SPECS[1:]
    left_col, right_col = st.columns(2)
    for idx, (_, label, icon, rel_path, desc) in enumerate(modules_only):
        target_col = left_col if idx % 2 == 0 else right_col
        with target_col:
            with st.container(border=True):
                st.markdown(f"**{icon} {label}**")
                st.caption(desc)
                page_file = PROJECT_ROOT / rel_path if rel_path else None
                if page_file and page_file.exists():
                    st.page_link(rel_path, label=f"Open {label}", icon=icon)
                else:
                    st.caption(f"Add `{rel_path}` to enable direct linking.")

    st.divider()
    st.caption("InsightMate AI | Smart Inventory Forecasting | Python + Streamlit + ML + Groq")


# --------------------------------------------------
# 2. NAVIGATION SETUP
# --------------------------------------------------
nav_pages = []
for key, label, icon, rel_path, desc in MODULE_SPECS:
    if key == "home":
        nav_pages.append(st.Page(home_page, title=label, icon=icon, default=True))
        continue

    page_file = PROJECT_ROOT / rel_path
    if page_file.exists():
        nav_pages.append(st.Page(str(page_file), title=label, icon=icon))
    else:
        def _make_placeholder(t: str, p: str, d: str):
            return lambda: _render_missing_page(t, p, d)

        nav_pages.append(
            st.Page(
                _make_placeholder(f"{icon} {label}", rel_path, desc),
                title=label,
                icon=icon,
                url_path=key,
            )
        )

with st.sidebar:
    st.title("📦 InsightMate AI")
    st.caption("Smart Inventory Management Platform")
    st.divider()

current_page = st.navigation(nav_pages, position="sidebar")

with st.sidebar:
    st.divider()
    st.caption("Version 1.0.0")

current_page.run()
