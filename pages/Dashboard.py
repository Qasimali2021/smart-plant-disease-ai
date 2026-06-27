import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    st.warning("🔐 Please login first.")
    st.stop()

API_URL = "http://127.0.0.1:8000"

st.title("📊 Analytics Dashboard")
st.caption("Real-time analytics of plant disease detections")

try:
    response = requests.get(f"{API_URL}/history")
    response.raise_for_status()
    data = response.json().get("history", [])

    if not data:
        st.warning("No detection history available yet.")
    else:
        df = pd.DataFrame(data)

        # Ensure correct data types
        df["confidence"] = pd.to_numeric(df["confidence"], errors="coerce")
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

        # ===============================
        # ✅ OVERVIEW METRICS
        # ===============================
        st.subheader("📈 Overview Metrics")

        total_scans = len(df)
        most_common = df["disease_name"].mode()[0]
        avg_conf = round(df["confidence"].mean(), 2)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Scans", total_scans)
        col2.metric("Most Common Disease", most_common)
        col3.metric("Average Confidence", f"{avg_conf} %")

        st.divider()

        # ===============================
        # ✅ PIE CHART
        # ===============================
        st.subheader("🧪 Healthy vs Diseased Distribution")

        disease_counts = df["disease_type"].value_counts()

        fig1, ax1 = plt.subplots(figsize=(5, 5))
        ax1.pie(
            disease_counts,
            labels=disease_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )
        ax1.set_title("Disease Type Distribution")
        ax1.axis("equal")

        st.pyplot(fig1)

        st.divider()

        # ===============================
        # ✅ TOP DISEASES BAR CHART
        # ===============================
        st.subheader("🦠 Most Detected Diseases")

        top_diseases = df["disease_name"].value_counts().head(5)

        fig2, ax2 = plt.subplots()
        top_diseases.plot(kind="bar", ax=ax2)
        ax2.set_xlabel("Disease Name")
        ax2.set_ylabel("Number of Cases")
        ax2.set_title("Top 5 Detected Diseases")
        plt.xticks(rotation=45)

        st.pyplot(fig2)

        st.divider()

        # ===============================
        # ✅ DETECTION TREND
        # ===============================
        st.subheader("📅 Detection Trend Over Time")

        trend = df.groupby(df["timestamp"].dt.date).size()

        fig3, ax3 = plt.subplots()
        trend.plot(kind="line", marker="o", ax=ax3)
        ax3.set_xlabel("Date")
        ax3.set_ylabel("Number of Detections")
        ax3.set_title("Daily Detection Trend")

        st.pyplot(fig3)

        st.success("✅ Dashboard updated successfully")

except requests.exceptions.RequestException:
    st.error("⚠ Unable to connect to backend API. Make sure FastAPI server is running.")
except Exception as e:
    st.error(f"Unexpected error: {str(e)}")