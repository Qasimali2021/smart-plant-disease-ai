import streamlit as st
from backend.database import authenticate_user

st.title("🔐 Smart Plant AI Login")

# Initialize auth state
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

# ✅ If already logged in → auto redirect to Home
if st.session_state["authenticated"]:
    st.success("✅ Already logged in")
    st.switch_page("Home.py")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):

    user = authenticate_user(username, password)

    if user:
        st.session_state["authenticated"] = True
        st.success("✅ Login Successful")
        st.switch_page("Home.py")   # ✅ redirect properly
    else:
        st.error("❌ Invalid Username or Password")