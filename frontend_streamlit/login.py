import streamlit as st

def show_login():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username and password:
            st.session_state.logged_in = True
            st.session_state.user = username
            st.success(f"Welcome {username}")
            st.rerun()
        else:
            st.warning("Enter username and password")