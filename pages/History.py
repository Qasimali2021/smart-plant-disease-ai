import streamlit as st
import requests
import pandas as pd

# ✅ Authentication Guard
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    st.warning("🔐 Please login first.")
    st.stop()

API_URL = "http://127.0.0.1:8000"

st.title("📜 Detection History")

try:
    response = requests.get(f"{API_URL}/history")
    response.raise_for_status()
    data = response.json().get("history", [])

    if not data:
        st.warning("No detection records found.")
    else:
        df = pd.DataFrame(data)

        st.subheader("📊 All Detection Records")

        st.dataframe(df, use_container_width=True)

        st.divider()

        # ✅ Download CSV
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇ Download History as CSV",
            data=csv,
            file_name="plant_disease_history.csv",
            mime="text/csv"
        )

        st.divider()

        # ✅ Clear History Button
        if st.button("🗑 Clear All History"):
            delete_response = requests.delete(f"{API_URL}/delete-history")

            if delete_response.status_code == 200:
                st.success("✅ History cleared successfully")
                st.rerun()
            else:
                st.error("❌ Failed to delete history")

        st.success(f"✅ Total Records: {len(df)}")

except requests.exceptions.RequestException:
    st.error("⚠ Unable to connect to backend API.")
except Exception as e:
    st.error(f"Unexpected error: {str(e)}")