import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="SupplyChain360 | Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📦 SupplyChain360")
st.markdown(
    "### Intelligent Supply Chain Analytics Platform"
)
st.caption(
    "End-to-end analytics | Demand Forecasting | Delivery Risk | Business Intelligence"
)

st.divider()
st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FA;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E0E5EC;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }

    h1, h2, h3 {
        color: #17365D;
    }

    section[data-testid="stSidebar"] {
        background-color: #EAF0F6;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
Welcome to SupplyChain360!

Analyze supply chain performance, explore business insights,
monitor delivery risks and forecast future demand.
""")

st.success("SupplyChain360 Dashboard is Ready!")

# Navigation
st.sidebar.markdown("## 📦 SupplyChain360")
st.sidebar.caption("Analytics Control Panel")
st.sidebar.divider()

page = st.sidebar.radio(
    "SELECT MODULE",
    [
        "📊 Overview",
        "📈 Demand Forecast",
        "🚚 Delivery Risk Analysis",
        "💼 Business Insights"
    ]
)

st.header(page)


# =====================================================
# 1. OVERVIEW
# =====================================================

if page == "📊 Overview":

    st.subheader("Monthly Business Summary")

    summary = pd.read_csv(
        "dashboard/powerbi_data/monthly_business_summary.csv"
    )
        # Monthly Filter

    months = ["All Months"] + summary["Order Year-Month"].astype(str).unique().tolist()

    selected_month = st.selectbox(
        "Select Month",
        months
    )

    if selected_month != "All Months":
        summary = summary[
            summary["Order Year-Month"].astype(str) == selected_month
        ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        f"{summary['Total_Sales'].sum():,.0f}"
    )

    col2.metric(
        "Total Profit",
        f"{summary['Total_Profit'].sum():,.0f}"
    )

    col3.metric(
        "Total Orders",
        f"{summary['Total_Orders'].sum():,.0f}"
    )

    col4.metric(
        "Total Demand",
        f"{summary['Total_Demand'].sum():,.0f}"
    )
    total_sales = summary["Total_Sales"].sum()
    total_profit = summary["Total_Profit"].sum()

    profit_margin = (
        (total_profit / total_sales) * 100
        if total_sales != 0 else 0
    )

    st.metric(
        "Overall Profit Margin",
        f"{profit_margin:.2f}%"
    )

    st.dataframe(summary, use_container_width=True)
    st.download_button(
        label="📥 Download Business Report",
        data=summary.to_csv(index=False).encode("utf-8"),
        file_name="SupplyChain360_Business_Report.csv",
        mime="text/csv"
    )

    st.subheader("Monthly Sales Trend")

    st.line_chart(
        summary.set_index("Order Year-Month")["Total_Sales"]
    )

    st.subheader("Monthly Profit Trend")

    st.line_chart(
        summary.set_index("Order Year-Month")["Total_Profit"]
    )


# =====================================================
# 2. DEMAND FORECAST
# =====================================================

elif page == "📈 Demand Forecast":

    st.subheader("Monthly Demand Forecast")

    forecast = pd.read_csv(
        "reports/ml_results/demand_forecast_results.csv"
    )

    forecast.columns = forecast.columns.str.strip()

    st.dataframe(
        forecast,
        use_container_width=True
    )
    st.download_button(
        label="📥 Download Demand Forecast",
        data=forecast.to_csv(index=False).encode("utf-8"),
        file_name="SupplyChain360_Demand_Forecast.csv",
        mime="text/csv"
    )

    st.subheader("Demand Forecast Visualization")

    numeric_columns = forecast.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:

        st.line_chart(
            forecast[numeric_columns]
        )

    else:
        st.warning("No numeric forecast columns available.")


# =====================================================
# 3. DELIVERY RISK ANALYSIS
# =====================================================

elif page == "🚚 Delivery Risk Analysis":

    st.subheader("Monthly Delivery Risk Analysis")

    delivery = pd.read_csv(
        "dashboard/powerbi_data/monthly_delivery_performance.csv"
    )

    delivery.columns = delivery.columns.str.strip()

    # Convert numeric columns safely

    numeric_cols = [
        "Total_Orders",
        "Average_Shipping_Days",
        "Average_Scheduled_Days",
        "Late_Risk_Percentage"
    ]

    for col in numeric_cols:
        delivery[col] = pd.to_numeric(
            delivery[col],
            errors="coerce"
        )

    # KPI Calculations

    total_orders = delivery["Total_Orders"].sum()

    avg_shipping = delivery["Average_Shipping_Days"].mean()

    avg_scheduled = delivery["Average_Scheduled_Days"].mean()

    avg_late_risk = delivery["Late_Risk_Percentage"].mean()

    # KPI Cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Orders",
        f"{total_orders:,.0f}"
    )

    col2.metric(
        "Avg Shipping Days",
        f"{avg_shipping:.2f}"
    )

    col3.metric(
        "Avg Scheduled Days",
        f"{avg_scheduled:.2f}"
    )

    col4.metric(
        "Late Risk",
        f"{avg_late_risk:.2f}%"
    )
    st.subheader("Delivery Risk Status")

    if avg_late_risk < 20:
        st.success("🟢 Low Delivery Risk")

    elif avg_late_risk < 40:
        st.warning("🟡 Medium Delivery Risk")

    else:
        st.error("🔴 High Delivery Risk")

    # Monthly Delivery Table

    st.subheader("Monthly Delivery Performance")

    st.dataframe(
        delivery,
        use_container_width=True
    )
    st.download_button(
        label="📥 Download Delivery Risk Report",
        data=delivery.to_csv(index=False).encode("utf-8"),
        file_name="SupplyChain360_Delivery_Risk_Report.csv",
        mime="text/csv"
    )

    # Late Risk Trend
    st.subheader("🔴 Highest Risk Month")

    highest_risk = delivery.loc[
        delivery["Late_Risk_Percentage"].idxmax()
    ]

    st.error(
        f"Highest Risk Month: {highest_risk['Order Year-Month']} "
        f"| Late Risk: {highest_risk['Late_Risk_Percentage']:.2f}%"
    )

    st.subheader("Monthly Late Risk Trend")

    st.line_chart(
        delivery.set_index("Order Year-Month")[
            "Late_Risk_Percentage"
        ]
    )

    # Shipping Comparison

    st.subheader("Shipping Days vs Scheduled Days")

    shipping_comparison = delivery.set_index(
        "Order Year-Month"
    )[
        [
            "Average_Shipping_Days",
            "Average_Scheduled_Days"
        ]
    ]

    st.line_chart(shipping_comparison)

    # Monthly Orders

    st.subheader("Monthly Order Volume")

    st.bar_chart(
        delivery.set_index("Order Year-Month")[
            "Total_Orders"
        ]
    )


# =====================================================
# 4. BUSINESS INSIGHTS
# =====================================================

elif page == "💼 Business Insights":

    st.subheader("Market Performance")

    market = pd.read_csv(
        "reports/sql_analysis/market_analysis.csv"
    )

    market.columns = market.columns.str.strip()

    st.dataframe(
        market,
        use_container_width=True
    )

    st.subheader("Profit by Market")

    st.bar_chart(
        market.set_index("Market")["Total_Profit"]
    )
    st.subheader("🏆 Top Performing Market")

    top_market = market.loc[
        market["Total_Profit"].idxmax()
    ]

    st.success(
        f"Top Market: {top_market['Market']} | "
        f"Total Profit: {top_market['Total_Profit']:,.2f}"
    )
    st.subheader("📊 Executive Business Summary")

    best_sales_market = market.loc[
        market["Total_Sales"].idxmax()
    ]

    best_profit_market = market.loc[
        market["Total_Profit"].idxmax()
    ]

    col1, col2 = st.columns(2)

    col1.success(
        f"Highest Sales Market: {best_sales_market['Market']}"
    )

    col2.success(
        f"Highest Profit Market: {best_profit_market['Market']}"
    )

    st.subheader("Sales by Market")

    st.bar_chart(
        market.set_index("Market")["Total_Sales"]
    )
    st.subheader("📊 Profit Margin by Market")

    market["Profit_Margin"] = (
        market["Total_Profit"] / market["Total_Sales"] * 100
    ).where(market["Total_Sales"] != 0, 0)

    st.bar_chart(
        market.set_index("Market")["Profit_Margin"]
    )

    # Category Performance

    st.subheader("Category Performance")

    category = pd.read_csv(
        "reports/sql_analysis/category_analysis.csv"
    )

    category.columns = category.columns.str.strip()

    st.dataframe(
        category,
        use_container_width=True
    )

    st.subheader("Sales by Category")

    st.bar_chart(
        category.set_index("Category Name")["Total_Sales"]
    )

    st.subheader("Quantity by Category")

    st.bar_chart(
        category.set_index("Category Name")["Total_Quantity"]
    )

    # Profit by Category

    st.subheader("Profit by Category")

    original_data = pd.read_csv(
        "data/raw/DataCoSupplyChainDataset.csv",
        encoding="latin1"
    )

    original_data.columns = original_data.columns.str.strip()

    profit_category = original_data.groupby(
        "Category Name"
    )["Order Profit Per Order"].sum().reset_index()

    st.dataframe(
        profit_category,
        use_container_width=True
    )

    st.bar_chart(
        profit_category.set_index(
            "Category Name"
        )["Order Profit Per Order"]
    )
    st.divider()

st.markdown("""
<div style="text-align:center; color:gray; padding:15px;">
    <h4>📦 SupplyChain360</h4>
    <p>Intelligent Supply Chain Analytics Platform</p>
    <p>Developed using Python | SQL | Machine Learning | Power BI | Streamlit</p>
    <small>© 2026 SupplyChain360 | All Rights Reserved</small>
</div>
""", unsafe_allow_html=True)