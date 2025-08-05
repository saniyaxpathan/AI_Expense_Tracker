# home.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# Set page configuration
st.set_page_config(page_title="Dashboard", page_icon="🏠")

# Apply minimal neutral style
st.markdown("""
    <style>
        body {background-color: #F5F5F5;}
        .stButton>button {
            background-color: #A1866F;
            color: white;
        }
        .css-1d391kg {background-color: #F5F5F5;}
    </style>
""", unsafe_allow_html=True)

st.title("🏠 Expense Tracker Dashboard")
st.markdown("Welcome to your personal finance dashboard. Track, analyze, and optimize your spending.")

# File path
file_path = "data/expenses.csv"

# Delete all data button
if st.button("🗑️ Delete All Expense Data"):
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df = df.iloc[0:0]  # Keep header
        df.to_csv(file_path, index=False)
        st.success("All expenses deleted! Please refresh the page.")

# Check for data
if not os.path.exists(file_path):
    st.warning("🚨 No expense data found. Go to 'Add Expense' page to add your first entry.")
    st.stop()

# Load and validate data
try:
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# Handle empty data
if df.empty:
    st.warning("📂 No expense data available yet. Go to 'Add Expense' page to enter your first expense.")
    st.stop()

# ---------------------- Summary Metrics ------------------------
total_spent = df['Amount'].sum()
top_category = df['Category'].value_counts().idxmax()

st.markdown("### 📊 Summary")
col1, col2 = st.columns(2)
col1.metric("💰 Total Spent", f"₹ {total_spent:.2f}")
col2.metric("🏆 Top Category", top_category)

st.markdown("---")

# ------------------- Pie Chart: Category Distribution -------------------
st.subheader("📌 Spending by Category")
category_summary = df.groupby("Category")["Amount"].sum()

fig1, ax1 = plt.subplots(figsize=(4.5, 4.5))  # compact size
ax1.pie(category_summary, labels=category_summary.index, autopct="%1.1f%%", startangle=90)
ax1.axis("equal")
st.pyplot(fig1)

# ------------------- Bar Chart: Monthly Trend -------------------
st.subheader("📆 Monthly Spending Trend")
df['Month'] = df['Date'].dt.to_period("M")
monthly_summary = df.groupby("Month")["Amount"].sum()

fig2, ax2 = plt.subplots(figsize=(6, 3.5))  # compact size
monthly_summary.plot(kind="bar", ax=ax2, color="#A1866F")
ax2.set_ylabel("₹ Spent")
ax2.set_xlabel("Month")
ax2.set_title("")
plt.xticks(rotation=45)
st.pyplot(fig2)



