# predict.py
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import os
from datetime import datetime
import random

st.set_page_config(page_title="Predict Expense", page_icon="🤖")
st.title("🤖 Predict Your Next Expense")
st.markdown("Get an estimate of your upcoming expenses based on your past spending habits. 📊")

file_path = "data/expenses.csv"

# Check for data file
if not os.path.exists(file_path):
    st.warning("🚨 No data found. Please add some expenses first.")
    st.stop()

# Load and validate data
df = pd.read_csv(file_path)
if df.empty or 'Date' not in df.columns or 'Category' not in df.columns or 'Amount' not in df.columns:
    st.warning("⚠️ Expense data is missing required columns or is empty.")
    st.stop()

# Preprocess
try:
    df['Month'] = pd.to_datetime(df['Date']).dt.month
    le = LabelEncoder()
    df['CategoryEncoded'] = le.fit_transform(df['Category'])

    # Features and Target
    X = df[['Month', 'CategoryEncoded']]
    y = df['Amount']

    # Train Model
    model = LinearRegression()
    model.fit(X, y)

except Exception as e:
    st.error(f"❌ Error during model training: {e}")
    st.stop()

# --- UI Styling ---
st.markdown("### 🔍 Fill the details below")

col1, col2 = st.columns(2)

with col1:
    month = st.selectbox("📅 Select Month", list(range(1, 13)), index=datetime.now().month - 1)
    month_name = datetime(2023, month, 1).strftime("%B")

with col2:
    category = st.selectbox("🛍️ Select Category", sorted(df['Category'].unique()))

# Encode input
try:
    category_encoded = le.transform([category])[0]
except:
    st.error("❌ Selected category not found in training data.")
    st.stop()

# Button & Prediction
if st.button("🔮 Predict My Expense", use_container_width=True):
    try:
        predicted_amount = model.predict([[month, category_encoded]])[0]

        st.markdown(
            f"""
            <div style='background-color:#e6f4ea;padding:20px;border-radius:10px'>
            <h3 style='color:#2e7d32;'>💸 Prediction Result</h3>
            <p>For <strong>{category}</strong> in <strong>{month_name}</strong>, your expected expense is:</p>
            <h2 style='color:#1b5e20;'>₹ {predicted_amount:.2f}</h2>
            </div>
            """, unsafe_allow_html=True
        )

        # Optional motivational message
        tips = [
            "🧠 Tip: Keep tracking daily to improve accuracy!",
            "💡 Insight: Regular small expenses can add up fast!",
            "🎯 Goal: Try to spend 10% less than last month!"
        ]
        st.info(random.choice(tips))

    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")



