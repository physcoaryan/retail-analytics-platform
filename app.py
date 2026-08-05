import streamlit as st
import pandas as pd

from src.analytics.revenue import (
    get_total_revenue,
    get_top_categories,
    get_top_sellers,
    get_average_order_value,
    get_monthly_revenue
)
from src.analytics.customers import get_unique_customers
from src.analytics.customers import get_average_rating

from src.dashboard.charts import (
    monthly_revenue_chart,
    top_categories_chart,
    top_sellers_chart
)


st.set_page_config(
    page_title="Retail Analytics Platform",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🛒 Retail Analytics Platform")
st.write("Welcome to the dashboard!")
st.caption("Executive Retail Performance Dashboard")
st.divider()


revenue = get_total_revenue()
top_categories = get_top_categories()
top_sellers = get_top_sellers()
average_order_value = get_average_order_value()
unique_customers = get_unique_customers()
average_rating = get_average_rating()
monthly_revenue = get_monthly_revenue()
monthly_revenue = monthly_revenue.iloc[:-2]


monthly_revenue["month"] = (
    pd.to_datetime(monthly_revenue["month"])
      .dt.strftime("%b %Y")
)

# st.metric(
#     label="Total Revenue",
#     value=f"₹ {revenue.iloc[0,0]:,.2f}"
# )

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Revenue",
        f"R$ {revenue.iloc[0,0]/1_000_000:.2f} M"
    )

with col2:
    st.metric(
        "👥 Unique Customers",
        f"{unique_customers.iloc[0,0]:,}"
    )

with col3:
    st.metric(
        "⭐ Avg Rating",
        f"{average_rating.iloc[0,0]} / 5"
    )

with col4:
    st.metric(
        "🛒 Avg Order Value",
        f"R$ {average_order_value.iloc[0,0]:,.2f}"
    )

st.divider()

st.subheader("📈 Monthly Revenue Trend")

st.plotly_chart(
    monthly_revenue_chart(monthly_revenue),
    use_container_width=True
)

highest_month = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]

st.caption(
    f"📌 Highest Revenue Month: **{highest_month['month']}** "
    f"(₹ {highest_month['revenue']:,.2f})"
)

with st.expander("View Raw Data"):
    st.dataframe(
        monthly_revenue,
        use_container_width=True
    )

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("🛍 Top Categories")
    st.plotly_chart(
        top_categories_chart(top_categories),
        use_container_width=True
    )
    highest_category = top_categories.iloc[0]

    st.caption(
        f"📌 Highest Revenue Category: **{highest_category['category']}** "
        f"(₹ {highest_category['revenue']:,.2f})"
    )
    with st.expander("View Raw Data"):
        st.dataframe(
            top_categories,
            use_container_width=True
    )

with right:
    st.subheader("🏪 Top Sellers")
    st.plotly_chart(
        top_sellers_chart(top_sellers),
        use_container_width=True
    )
    highest_seller = top_sellers.iloc[0]

    st.caption(
        f"📌 Highest Revenue Seller: **{highest_seller['seller_id']}** "
        f"(₹ {highest_seller['revenue']:,.2f})"
    )
    with st.expander("View Raw Data"):
        st.dataframe(
            top_sellers,
            use_container_width=True
    )

st.divider()

st.subheader("💡 Business Summary")

st.success(f"""
**Highest Revenue Month:**  
{highest_month['month']} (R$ {highest_month['revenue']:,.2f})

**Highest Revenue Category:**  
{highest_category['category']} (R$ {highest_category['revenue']:,.2f})

**Highest Revenue Seller:**  
{highest_seller['seller_id'][:8]}... (R$ {highest_seller['revenue']:,.2f})
""")

with st.container():
    st.write("**AI-based Recommendations:**  Coming Soon 🚀")

st.divider()

st.caption(
    "Retail Analytics Platform | Built with Python • MySQL • Streamlit • Plotly"
)