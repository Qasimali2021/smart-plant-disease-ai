import streamlit as st
from backend.database import create_user

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if st.session_state["authenticated"]:
    st.switch_page("Home.py")

st.title("📝 Create New User Account")

username = st.text_input("Choose Username")
password = st.text_input("Choose Password", type="password")

if st.button("Create Account"):

    if username and password:
        create_user(username, password)
        st.success("✅ Account created successfully!")
        st.info("Now go to Login page to login.")
    else:
        st.warning("⚠ Please enter username and password.")