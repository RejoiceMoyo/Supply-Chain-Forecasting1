import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import io

st.set_page_config(page_title="Supply Chain Forecast Dashboard", layout="wide", initial_sidebar_state="expanded")

st.markdown("<h1 style='text-align: center; color: #4F8CFF; font-family: Arial Black; font-size: 48px;'>Supply Chain Analytics Dashboard</h1>", unsafe_allow_html=True)

# Load data
try:
    df = pd.read_csv("data/retail_sales_dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# ========== FILTERS ==========
st.markdown("<h2 style='text-align: center; color: #4F8CFF; font-family: Arial Black;'>Filters</h2>", unsafe_allow_html=True)

f_col1, f_col2, f_col3, f_col4, f_col5, f_col6 = st.columns(6)

with f_col1:
    categories = ["All"] + list(df["Product Category"].unique())
    category = st.selectbox("Category", categories, index=0)

with f_col2:
    genders = ["All"] + list(df["Gender"].unique())
    gender = st.selectbox("Gender", genders, index=0)

with f_col3:
    min_date = df["Date"].min()
    max_date = df["Date"].max()
    start_date = st.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)

with f_col4:
    end_date = st.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

with f_col5:
    min_age = int(df["Age"].min())
    max_age = int(df["Age"].max())
    age_range = st.slider("Age Range", min_age, max_age, (min_age, max_age))

with f_col6:
    min_quantity = int(df["Quantity"].min())
    max_quantity = int(df["Quantity"].max())
    quantity_range = st.slider("Quantity Range", min_quantity, max_quantity, (min_quantity, max_quantity))

# Apply filters
filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df["Product Category"] == category]

if gender != "All":
    filtered_df = filtered_df[filtered_df["Gender"] == gender]

filtered_df = filtered_df[(filtered_df["Date"] >= pd.Timestamp(start_date)) & 
                          (filtered_df["Date"] <= pd.Timestamp(end_date))]

filtered_df = filtered_df[(filtered_df["Age"] >= age_range[0]) &
                          (filtered_df["Age"] <= age_range[1])]

filtered_df = filtered_df[(filtered_df["Quantity"] >= quantity_range[0]) &
                          (filtered_df["Quantity"] <= quantity_range[1])]

st.markdown(f"<h3 style='text-align: center; color: #2ECC71;'>Showing: {category} | Gender: {gender} | Age: {age_range[0]}-{age_range[1]} | Quantity: {quantity_range[0]}-{quantity_range[1]} | {start_date} to {end_date}</h3>", unsafe_allow_html=True)

# ========== DOWNLOAD BUTTON ==========
st.divider()

csv = filtered_df.to_csv(index=False)
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name=f"sales_data_{start_date}_{end_date}.csv",
    mime="text/csv"
)

# ========== METRIC CARDS ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #4F8CFF; font-family: Arial Black;'>Key Metrics</h2>", unsafe_allow_html=True)

m_col1, m_col2, m_col3, m_col4 = st.columns(4)

total_sales = filtered_df["Total Amount"].sum()
avg_daily_sales = filtered_df.groupby("Date")["Total Amount"].sum().mean()
total_transactions = len(filtered_df)
avg_transaction = filtered_df["Total Amount"].mean()

with m_col1:
    st.metric("Total Sales", f"${total_sales:,.2f}", delta=None)

with m_col2:
    st.metric("Avg Daily Sales", f"${avg_daily_sales:,.2f}", delta=None)

with m_col3:
    st.metric("Total Transactions", total_transactions, delta=None)

with m_col4:
    st.metric("Avg Transaction", f"${avg_transaction:,.2f}", delta=None)

# ========== AGE ANALYSIS ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #E74C3C; font-family: Arial Black;'>Age Demographics</h2>", unsafe_allow_html=True)

age_col1, age_col2, age_col3, age_col4 = st.columns(4)

avg_age = filtered_df["Age"].mean()
age_group_sales = filtered_df.groupby(pd.cut(filtered_df["Age"], bins=[0, 30, 40, 50, 100]))["Total Amount"].sum()
top_age_group = age_group_sales.idxmax()
top_age_group_sales = age_group_sales.max()
age_groups = filtered_df.groupby(pd.cut(filtered_df["Age"], bins=[0, 30, 40, 50, 100])).size()
most_active_age = age_groups.idxmax()

with age_col1:
    st.metric("Avg Customer Age", f"{avg_age:.1f} years", delta=None)

with age_col2:
    st.metric("Top Age Group Sales", f"${top_age_group_sales:,.2f}", delta=None)

with age_col3:
    st.metric("Total Customers", len(filtered_df), delta=None)

with age_col4:
    st.metric("Age Range", f"{filtered_df['Age'].min()}-{filtered_df['Age'].max()}", delta=None)

# Age distribution chart
st.divider()
st.markdown("<h3 style='color: #E74C3C;'>Sales by Age Group</h3>", unsafe_allow_html=True)

age_bin_sales = filtered_df.groupby(pd.cut(filtered_df["Age"], bins=[0, 30, 40, 50, 100], labels=["18-30", "31-40", "41-50", "51+"])).agg({
    "Total Amount": "sum",
    "Transaction ID": "count"
}).reset_index()
age_bin_sales.columns = ["Age Group", "Total Sales", "Customer Count"]

fig_age = px.bar(age_bin_sales, x="Age Group", y="Total Sales",
                 color="Total Sales", color_continuous_scale=["#161B22", "#E74C3C", "#F1C40F"],
                 title="Total Sales by Age Group",
                 template="plotly_dark",
                 hover_data={"Customer Count": True, "Total Sales": ":.2f"})
fig_age.update_layout(hovermode="x unified", height=350)
st.plotly_chart(fig_age, use_container_width=True)

# ========== QUANTITY ANALYSIS ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #B8704F; font-family: Arial Black;'>Quantity & Demand Planning</h2>", unsafe_allow_html=True)

qty_col1, qty_col2, qty_col3, qty_col4 = st.columns(4)

total_quantity = filtered_df["Quantity"].sum()
avg_quantity_per_transaction = filtered_df["Quantity"].mean()
avg_price_per_unit = filtered_df["Price per Unit"].mean()
revenue_per_unit_qty = (filtered_df["Total Amount"] / filtered_df["Quantity"]).mean()

with qty_col1:
    st.metric("Total Units Sold", f"{int(total_quantity):,}", delta=None)

with qty_col2:
    st.metric("Avg Units/Transaction", f"{avg_quantity_per_transaction:.2f}", delta=None)

with qty_col3:
    st.metric("Avg Price/Unit", f"${avg_price_per_unit:,.2f}", delta=None)

with qty_col4:
    st.metric("Avg Revenue/Unit", f"${revenue_per_unit_qty:,.2f}", delta=None)

# Quantity by category
st.divider()
qty_by_category = filtered_df.groupby("Product Category").agg({
    "Quantity": "sum",
    "Total Amount": "sum"
}).reset_index()
qty_by_category.columns = ["Product Category", "Total Quantity", "Total Sales"]

col_qty1, col_qty2 = st.columns(2)

with col_qty1:
    st.markdown("<h3 style='color: #B8704F;'>Units Sold by Category</h3>", unsafe_allow_html=True)
    fig_qty = px.bar(qty_by_category, x="Product Category", y="Total Quantity",
                     color="Total Quantity", color_continuous_scale=["#161B22", "#B8704F", "#F1C40F"],
                     title="Total Units by Category",
                     template="plotly_dark",
                     hover_data={"Total Quantity": True})
    fig_qty.update_layout(hovermode="x unified", height=350)
    st.plotly_chart(fig_qty, use_container_width=True)

with col_qty2:
    st.markdown("<h3 style='color: #2ECC71;'>Quantity vs Revenue Efficiency</h3>", unsafe_allow_html=True)
    fig_qty_rev = px.scatter(qty_by_category, x="Total Quantity", y="Total Sales",
                             size="Total Quantity", color="Product Category",
                             title="Quantity vs Revenue by Category",
                             template="plotly_dark",
                             hover_data={"Product Category": True, "Total Quantity": True, "Total Sales": ":.2f"})
    fig_qty_rev.update_layout(hovermode="closest", height=350)
    st.plotly_chart(fig_qty_rev, use_container_width=True)

# ========== PRICE PER UNIT ANALYSIS ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #F1C40F; font-family: Arial Black;'>Price Per Unit Analysis</h2>", unsafe_allow_html=True)

price_col1, price_col2, price_col3, price_col4 = st.columns(4)

avg_price = filtered_df["Price per Unit"].mean()
max_price = filtered_df["Price per Unit"].max()
min_price = filtered_df["Price per Unit"].min()
price_spread = max_price - min_price

with price_col1:
    st.metric("Avg Price/Unit", f"${avg_price:,.2f}", delta=None)

with price_col2:
    st.metric("Max Price/Unit", f"${max_price:,.2f}", delta=None)

with price_col3:
    st.metric("Min Price/Unit", f"${min_price:,.2f}", delta=None)

with price_col4:
    st.metric("Price Spread", f"${price_spread:,.2f}", delta=None)

price_by_category = filtered_df.groupby("Product Category")["Price per Unit"].mean().reset_index()

st.divider()
st.markdown("<h3 style='color: #F1C40F;'>Average Price Per Unit by Category</h3>", unsafe_allow_html=True)

fig_price = px.bar(price_by_category, x="Product Category", y="Price per Unit",
                   color="Price per Unit", color_continuous_scale=["#161B22", "#F1C40F", "#B8704F"],
                   title="Average Price Per Unit by Category",
                   template="plotly_dark",
                   hover_data={"Price per Unit": ":.2f"})
fig_price.update_layout(hovermode="x unified", height=350)
st.plotly_chart(fig_price, use_container_width=True)

price_qty_scatter = filtered_df.groupby("Product Category").agg({
    "Price per Unit": "mean",
    "Quantity": "sum"
}).reset_index()

st.markdown("<h3 style='color: #B8704F;'>Price vs Quantity by Category</h3>", unsafe_allow_html=True)
fig_price_qty = px.scatter(price_qty_scatter, x="Price per Unit", y="Quantity",
                           size="Quantity", color="Product Category",
                           title="Price vs Quantity",
                           template="plotly_dark",
                           hover_data={"Product Category": True, "Price per Unit": ":.2f", "Quantity": True})
fig_price_qty.update_layout(hovermode="closest", height=350)
st.plotly_chart(fig_price_qty, use_container_width=True)

# ========== CUSTOMER ANALYSIS ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #2ECC71; font-family: Arial Black;'>Customer Analysis</h2>", unsafe_allow_html=True)

customer_col1, customer_col2, customer_col3, customer_col4 = st.columns(4)

unique_customers = filtered_df["Customer ID"].nunique()
customer_frequency = filtered_df["Customer ID"].value_counts()
repeat_customers = int((customer_frequency > 1).sum())
repeat_rate = (repeat_customers / unique_customers * 100) if unique_customers else 0
top_customer_visits = int(customer_frequency.max()) if not customer_frequency.empty else 0

with customer_col1:
    st.metric("Unique Customers", unique_customers, delta=None)

with customer_col2:
    st.metric("Repeat Customers", repeat_customers, delta=None)

with customer_col3:
    st.metric("Repeat Rate", f"{repeat_rate:.1f}%", delta=None)

with customer_col4:
    st.metric("Top Customer Visits", top_customer_visits, delta=None)

customer_top = customer_frequency.head(10).reset_index()
customer_top.columns = ["Customer ID", "Transactions"]

st.divider()
st.markdown("<h3 style='color: #2ECC71;'>Top Customers by Transaction Count</h3>", unsafe_allow_html=True)

fig_customer = px.bar(customer_top, x="Customer ID", y="Transactions",
                      color="Transactions", color_continuous_scale=["#161B22", "#2ECC71", "#4F8CFF"],
                      title="Top Customers",
                      template="plotly_dark",
                      hover_data={"Transactions": True})
fig_customer.update_layout(hovermode="x unified", height=350)
st.plotly_chart(fig_customer, use_container_width=True)

# ========== DATA PREVIEW ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #2ECC71; font-family: Arial Black;'>Data Preview</h2>", unsafe_allow_html=True)
st.dataframe(filtered_df.head(10))

# ========== SALES BY CATEGORY ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #F1C40F; font-family: Arial Black;'>Sales by Product Category</h2>", unsafe_allow_html=True)

category_sales = filtered_df.groupby("Product Category")["Total Amount"].sum().reset_index()
fig1 = px.bar(category_sales, x="Product Category", y="Total Amount", 
              color="Total Amount", color_continuous_scale=["#161B22", "#4F8CFF", "#2ECC71"],
              title="Total Sales by Category",
              template="plotly_dark",
              hover_data={"Total Amount": ":.2f"})
fig1.update_layout(hovermode="x unified", height=400)
st.plotly_chart(fig1, use_container_width=True)

# ========== TIME SERIES ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #4F8CFF; font-family: Arial Black;'>Time Series Analysis</h2>", unsafe_allow_html=True)

filtered_df_sorted = filtered_df.sort_values("Date")
weekly_sales = filtered_df_sorted.set_index("Date")["Total Amount"].resample("W").sum().reset_index()
daily_sales = filtered_df_sorted.groupby("Date")["Total Amount"].sum().reset_index()

col1, col2 = st.columns(2)

with col1:
    st.markdown("<h3 style='color: #4F8CFF;'>Weekly Sales Trend</h3>", unsafe_allow_html=True)
    fig2 = px.line(weekly_sales, x="Date", y="Total Amount",
                   title="Weekly Sales",
                   template="plotly_dark",
                   markers=True,
                   line_shape="spline")
    fig2.update_traces(line_color="#4F8CFF", marker_size=6)
    fig2.update_layout(hovermode="x unified", height=400)
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.markdown("<h3 style='color: #2ECC71;'>Demand Forecast (3-Week MA)</h3>", unsafe_allow_html=True)
    weekly_sales["MA_3Week"] = weekly_sales["Total Amount"].rolling(3).mean()
    
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=weekly_sales["Date"], y=weekly_sales["Total Amount"],
                              mode="lines+markers", name="Actual Demand",
                              line=dict(color="#4F8CFF", width=2), marker_size=6))
    fig3.add_trace(go.Scatter(x=weekly_sales["Date"], y=weekly_sales["MA_3Week"],
                              mode="lines", name="Forecast (3-week MA)",
                              line=dict(color="#2ECC71", width=3, dash="dash")))
    fig3.update_layout(title="Sales vs Forecast", template="plotly_dark",
                       hovermode="x unified", height=400)
    st.plotly_chart(fig3, use_container_width=True)

# ========== DAILY TREND ==========
st.divider()
st.markdown("<h2 style='text-align: center; color: #F1C40F; font-family: Arial Black;'>Daily Sales Trend</h2>", unsafe_allow_html=True)

fig4 = px.line(daily_sales, x="Date", y="Total Amount",
               title="Daily Sales",
               template="plotly_dark",
               markers=True)
fig4.update_traces(line_color="#F1C40F", line_width=2, marker_size=4)
fig4.update_layout(hovermode="x unified", height=400)
st.plotly_chart(fig4, use_container_width=True)