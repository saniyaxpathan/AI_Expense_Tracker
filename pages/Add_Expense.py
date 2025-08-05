# Add_Expense.py
import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="Add Expense", page_icon="📝")

st.title("📝 Add New Expense")

# Categories for dropdown
categories = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Groceries", "Health", "Others"]

# Expense Form
amount = st.number_input("💰 Amount Spent (₹)", min_value=0.0, step=1.0)
description = st.text_input("📝 Description", placeholder="e.g., Zomato order, Uber ride")
date = st.date_input("📅 Date", value=datetime.today())
category = st.selectbox("📂 Category", categories)

if st.button("✅ Save Expense"):
    # Create a dictionary
    expense = {
        "Amount": amount,
        "Description": description,
        "Date": date,
        "Category": category
    }

    # Convert to DataFrame
    df_new = pd.DataFrame([expense])

    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)

    # Append to CSV
    file_path = "data/expenses.csv"
    if os.path.exists(file_path):
        df_existing = pd.read_csv(file_path)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_combined = df_new

    df_combined.to_csv(file_path, index=False)
    st.success("✅ Expense saved successfully!")

  