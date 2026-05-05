import streamlit as st
import pandas as pd
import plotly.express as px

from src.processor import process_returns

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Returns Dashboard", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
.big-title {
    font-size:38px !important;
    font-weight:700;
    color:#4CAF50;
}
.section {
    font-size:22px;
    font-weight:600;
    margin-top:20px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown('<div class="big-title">📦 E-commerce Returns Dashboard</div>', unsafe_allow_html=True)
st.caption("Upload your data and analyze returns instantly 🚀")

st.markdown("---")

# -------------------- FILE UPLOAD --------------------
col1, col2 = st.columns(2)

with col1:
    orders_file = st.file_uploader("📄 Upload Orders CSV", type=["csv"])

with col2:
    returns_file = st.file_uploader("📄 Upload Returns CSV", type=["csv"])

# -------------------- PROCESS --------------------
if orders_file and returns_file:

    orders = pd.read_csv(orders_file)
    returns = pd.read_csv(returns_file)

    # Basic validation
    required_cols = ["order_id", "order_date", "amount"]
    if not all(col in orders.columns for col in required_cols):
        st.error("Orders CSV must contain: order_id, order_date, amount")
        st.stop()

    required_cols_returns = ["order_id", "return_date", "reason"]
    if not all(col in returns.columns for col in required_cols_returns):
        st.error("Returns CSV must contain: order_id, return_date, reason")
        st.stop()

    result_df = process_returns(orders, returns)

    # -------------------- METRICS --------------------
    st.markdown('<div class="section">📊 Key Metrics</div>', unsafe_allow_html=True)

    total = len(result_df)
    approved = (result_df["status"] == "APPROVED").sum()
    rejected = (result_df["status"] == "REJECTED").sum()
    late = (result_df["status"] == "LATE").sum()
    total_refund = result_df["refund"].sum()

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("📦 Total", total)
    col2.metric("✅ Approved", approved, f"{approved/total*100:.1f}%")
    col3.metric("❌ Rejected", rejected)
    col4.metric("⏳ Late", late)
    col5.metric("💰 Refund", f"₹ {total_refund:,.0f}")

    st.info(f"📌 Approval Rate: {(approved/total)*100:.1f}%")

    st.markdown("---")

    # -------------------- CHARTS --------------------
    st.markdown('<div class="section">📊 Analytics</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    # Bar chart
    with col1:
        st.subheader("Status Distribution")

        bar_df = result_df["status"].value_counts().reset_index()
        bar_df.columns = ["status", "count"]

        fig_bar = px.bar(
            bar_df,
            x="status",
            y="count",
            color="status",
            text="count",
        )

        st.plotly_chart(fig_bar, use_container_width=True)

    # Pie chart
    with col2:
        st.subheader("Return Breakdown")

        fig_pie = px.pie(
            result_df,
            names="status",
            color="status",
            color_discrete_map={
                "APPROVED": "#4CAF50",
                "REJECTED": "#F44336",
                "LATE": "#FFC107"
            }
        )

        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("---")

    # -------------------- TABLE --------------------
    st.markdown('<div class="section">📋 Processed Data</div>', unsafe_allow_html=True)

    status_filter = st.selectbox("Filter by Status", ["ALL", "APPROVED", "REJECTED", "LATE"])

    if status_filter != "ALL":
        filtered_df = result_df[result_df["status"] == status_filter]
    else:
        filtered_df = result_df

    st.dataframe(filtered_df, use_container_width=True, height=300)

    st.markdown("---")

    # -------------------- DOWNLOAD --------------------
    st.markdown('<div class="section">⬇ Download Report</div>', unsafe_allow_html=True)

    csv = result_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="refund_report.csv",
        mime="text/csv"
    )

else:
    st.info("👆 Please upload both CSV files to begin")