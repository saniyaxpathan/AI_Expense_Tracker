# analytics.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="Analytics", page_icon="📊")
st.title("📊 Expense Analytics")

# Load data
file_path = "data/expenses.csv"
if not os.path.exists(file_path):
    st.warning("🚨 No data found. Please add expenses first.")
    st.stop()

df = pd.read_csv(file_path)
df['Date'] = pd.to_datetime(df['Date'])

# Sidebar Filters
st.sidebar.header("🔍 Filter Expenses")

start_date = st.sidebar.date_input("Start Date", value=df['Date'].min())
end_date = st.sidebar.date_input("End Date", value=df['Date'].max())

categories = ["All"] + sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("📂 Category", categories)

search_text = st.sidebar.text_input("🔎 Search by Description")

# Apply Filters
filtered_df = df[
    (df['Date'] >= pd.to_datetime(start_date)) &
    (df['Date'] <= pd.to_datetime(end_date))
]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]

if search_text:
    filtered_df = filtered_df[filtered_df['Description'].str.contains(search_text, case=False)]

# Summary Table
st.subheader("📋 Filtered Expense Records")
st.write(f"Showing {len(filtered_df)} records")
st.dataframe(filtered_df)

if filtered_df.empty:
    st.info("No data matches the filters.")
    st.stop()

# 📊 1. Pie Chart – Spending by Category
st.markdown("---")
st.subheader("📊 Spending by Category")

category_summary = filtered_df.groupby("Category")["Amount"].sum()

fig1, ax1 = plt.subplots()
ax1.pie(category_summary, labels=category_summary.index, autopct="%1.1f%%", startangle=90)
ax1.axis("equal")
st.pyplot(fig1)

# 📈 2. Line Chart – Monthly Spending Trend
st.subheader("📈 Monthly Spending Trend")

filtered_df['Month'] = filtered_df['Date'].dt.to_period("M").astype(str)
monthly_trend = filtered_df.groupby("Month")["Amount"].sum()

fig2, ax2 = plt.subplots()
monthly_trend.plot(kind="line", marker='o', ax=ax2)
plt.ylabel("₹ Spent")
plt.xlabel("Month")
plt.xticks(rotation=45)
st.pyplot(fig2)

# 📉 3. Bar Chart – Top Spending Categories
st.subheader("📉 Top Spending Categories")

top_categories = filtered_df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

fig3, ax3 = plt.subplots()
top_categories.plot(kind='bar', ax=ax3)
plt.ylabel("₹ Spent")
plt.xlabel("Category")
plt.xticks(rotation=45)
st.pyplot(fig3)


    