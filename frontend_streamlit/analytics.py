import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests

def show_analytics():

    st.title("📊 Analytics Dashboard")

    # 🔒 login check
    if not st.session_state.get("logged_in"):
        st.warning("🔒 Please login first")
        return

    # 🔄 Fetch data
    try:
        response = requests.get("http://127.0.0.1:5000/history/")
        data = response.json()

        if not data:
            st.warning("No data available")
            return

        df = pd.DataFrame(data)

    except Exception as e:
        st.error(f"Backend error: {e}")
        return

    # ================= METRICS ================= #
    st.markdown("## 📈 Summary")

    col1, col2, col3 = st.columns(3)

    total = len(df)
    avg_price = df["predicted_price"].mean()
    max_profit = (df["predicted_price"] - df["cost"]).max()

    col1.metric("Total Predictions", total)
    col2.metric("Avg Price", f"₹{round(avg_price,2)}")
    col3.metric("Max Profit", f"₹{round(max_profit,2)}")

    st.markdown("---")

    # ================= CHARTS ================= #
    st.markdown("## 📊 Insights")

    col1, col2 = st.columns(2)

    # 📊 Chart 1
    with col1:
        st.markdown("### 💰 Cost vs Predicted Price")
        fig1, ax1 = plt.subplots()
        fig1.set_size_inches(3, 2)  # ✅ small size
        ax1.plot(df["cost"], df["predicted_price"], marker='o')
        ax1.set_xlabel("Cost")
        ax1.set_ylabel("Price")
        st.pyplot(fig1, use_container_width=False)

    # 📊 Chart 2
    with col2:
        st.markdown("### 📊 Demand vs Price")
        fig2, ax2 = plt.subplots()
        fig2.set_size_inches(3, 2)  # ✅ small size
        ax2.scatter(df["demand"], df["predicted_price"])
        ax2.set_xlabel("Demand")
        ax2.set_ylabel("Price")
        st.pyplot(fig2, use_container_width=False)

    st.markdown("---")

    # ================= TABLE ================= #
    st.markdown("### 📜 Data Table")
    st.dataframe(df, use_container_width=True)