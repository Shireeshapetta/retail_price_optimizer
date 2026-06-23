import streamlit as st

# 🎨 CSS
def load_css():
    with open("styles.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# 🚀 SMART NAVBAR
def navbar():

    is_logged_in = st.session_state.get("logged_in", False)

    if not is_logged_in:
        col1, col2 = st.columns(2)

        if col1.button("🏠 Dashboard"):
            st.switch_page("app.py")

        if col2.button("🔐 Login"):
            st.switch_page("pages/4_Login.py")

    else:
        col1, col2, col3, col4, col5, col6 = st.columns(6)

        if col1.button("🏠 Dashboard"):
            st.switch_page("app.py")

        if col2.button("💰 Predict"):
            st.switch_page("pages/1_Predict.py")

        if col3.button("📊 Analytics"):
            st.switch_page("pages/2_Analytics.py")

        if col4.button("📜 History"):
            st.switch_page("pages/3_History.py")

        if col5.button("🤖 Chatbot"):
            st.switch_page("pages/5_Chatbot.py")

        if col6.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.switch_page("app.py")