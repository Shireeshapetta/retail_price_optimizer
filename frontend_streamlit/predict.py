import streamlit as st
import requests

def show_predict():

    st.markdown("<h1 style='text-align:center;'>💰 AI Price Optimizer</h1>", unsafe_allow_html=True)

    # Inputs
    col1, col2 = st.columns(2)

    with col1:
        cost = st.number_input("💸 Cost Price", 0.0)
        competitor = st.number_input("🏪 Competitor Price", 0.0)

    with col2:
        demand = st.slider("📊 Demand Level", 0.0, 10.0, 1.0)

    st.markdown("---")

    if st.button("🚀 Predict Optimal Price"):

        with st.spinner("Analyzing market..."):
            try:
                # 🔹 Step 1: Prediction
                response = requests.post(
                    "http://127.0.0.1:5000/predict/",
                    json={
                        "cost": cost,
                        "competitor": competitor,
                        "demand": demand
                    }
                )

                if response.status_code == 200:
                    result = response.json()
                    predicted_price = result["optimal_price"]

                    st.markdown("## 📈 Results")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric("💰 Optimal Price", f"₹ {round(predicted_price, 2)}")

                    with col2:
                        profit = predicted_price - cost
                        st.metric("📊 Profit", f"₹ {round(profit, 2)}")

                    st.markdown("---")

                    # 🔹 Step 2: LLM Explanation
                    with st.spinner("Generating AI insights..."):
                        llm_response = requests.post(
                            "http://127.0.0.1:5000/ai/explain",
                            json={
                                "cost": cost,
                                "competitor": competitor,
                                "demand": demand,
                                "predicted_price": predicted_price
                            }
                        )

                    # 🔥 FIXED INDENTATION HERE
                    if llm_response.status_code == 200:
                        data = llm_response.json()
                        explanation = data.get("explanation", "No explanation available")

                        st.markdown("### 🤖 AI Insight")

                        st.markdown(f"""
                        <div style="
                            background-color: #f5f5f5;
                            color: #000000;
                            padding: 15px;
                            border-radius: 10px;
                            border: 1px solid #ddd;
                            font-size: 16px;
                        ">
                        {explanation}
                        </div>
                        """, unsafe_allow_html=True)

                    else:
                        st.error("❌ Failed to get AI explanation")

                else:
                    st.error(f"❌ Server Error: {response.text}")

            except Exception as e:
                st.error(f"❌ Error: {e}")