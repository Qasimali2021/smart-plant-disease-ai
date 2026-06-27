import streamlit as st
import streamlit as st

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    st.warning("🔐 Please login from the sidebar.")
    st.stop()

    # ✅ Logout Button in Sidebar
if st.session_state.get("authenticated"):
    if st.sidebar.button("🚪 Logout"):
        st.session_state["authenticated"] = False
        st.switch_page("pages/Login.py")

st.set_page_config(
    page_title="Smart Plant AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
# 🌿 Smart Plant Disease Monitoring & Advisory System

### AI-Powered Crop Health Analysis Platform

This system uses Artificial Intelligence to:

- 🔍 Detect plant leaf diseases
- 📊 Store detection history
- 📈 Provide analytics dashboard
- 📄 Generate downloadable reports
- 📷 Support real-time webcam detection

---

## 🚀 Features

✅ AI-Based Disease Detection  
✅ Severity & Confidence Analysis  
✅ Persistent Database Storage  
✅ Interactive Analytics Dashboard  
✅ PDF Report Generation  
✅ Modern Multi-Page Interface  

---

## 🎓 Academic Information

**Project Type:** Final Year Project  
**Domain:** Artificial Intelligence & Agriculture  
**Architecture:** FastAPI + Streamlit + SQLite  
**Version:** 2.0  

---

👉 Use the sidebar to navigate through the system.
""")

st.success("✅ System Ready for Disease Detection")

st.divider()
st.markdown(
    """
    ---
    © 2026 Smart Plant AI System  
    Developed for Final Year Project  
    Department of Computer Science
    """
)