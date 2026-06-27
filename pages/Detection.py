import streamlit as st
import requests
from PIL import Image
from backend.report_generator import generate_pdf_report

# ==============================
# ✅ Authentication Guard
# ==============================
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    st.warning("🔐 Please login first.")
    st.stop()

API_URL = "http://127.0.0.1:8000"

st.title("🔍 AI Disease Detection")
st.write("Upload a leaf image or use webcam for real-time detection.")

option = st.radio("Choose Input Method:", ["Upload Image", "Use Webcam"])

image_bytes = None

# ==============================
# ✅ Upload Option
# ==============================
if option == "Upload Image":
    uploaded_file = st.file_uploader(
        "Upload Leaf Image",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", width=400)
        image_bytes = uploaded_file.getvalue()

# ==============================
# ✅ Webcam Option
# ==============================
elif option == "Use Webcam":
    camera_image = st.camera_input("Capture Leaf Image")

    if camera_image is not None:
        image = Image.open(camera_image)
        st.image(image, caption="Captured Image", width=400)
        image_bytes = camera_image.getvalue()

# ==============================
# ✅ Detection Button
# ==============================
if image_bytes is not None:

    if st.button("🚀 Detect Disease"):

        with st.spinner("Analyzing Leaf..."):

            try:
                files = {"file": ("leaf.jpg", image_bytes, "image/jpeg")}
                response = requests.post(f"{API_URL}/detect", files=files)

                if response.status_code == 200:
                    st.session_state["last_result"] = response.json()
                else:
                    st.error("❌ API Error")

            except Exception as e:
                st.error(f"Error: {str(e)}")

# ==============================
# ✅ Display Result (Persistent)
# ==============================
if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    st.success("✅ Analysis Complete")

    st.subheader("🦠 Disease Analysis Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("🌿 Plant Name", result.get("plant_name", "Unknown"))
    col2.metric("🦠 Disease Name", result.get("disease_name"))
    col3.metric("⚠ Severity", result.get("severity"))

    st.write("### Confidence Level")

    confidence = result.get("confidence", 0)
    st.progress(int(confidence))
    st.write(f"**{confidence}% Model Confidence**")

    st.caption(f"🕒 Analyzed on: {result.get('analysis_timestamp')}")

    # ✅ Detailed Information
    if result.get("disease_detected"):

        st.subheader("📋 Symptoms")
        for s in result.get("symptoms", []):
            st.write(f"- {s}")

        st.subheader("⚠ Possible Causes")
        for c in result.get("possible_causes", []):
            st.write(f"- {c}")

        st.subheader("💊 Treatment")
        for t in result.get("treatment", []):
            st.write(f"- {t}")

    st.divider()

    # ==============================
    # ✅ AI Explainability Section
    # ==============================
    st.subheader("🧠 AI Explanation")

    explanation_text = result.get("explanation", "No explanation available.")
    st.info(explanation_text)

    # Confidence Interpretation
    if confidence >= 90:
        st.success("✅ Very High Prediction Reliability")
    elif confidence >= 80:
        st.warning("⚠ Moderate to High Prediction Reliability")
    else:
        st.error("❗ Lower Confidence – Consider Retaking Clearer Image")

    st.divider()

    # ==============================
    # ✅ PDF Report Section
    # ==============================
    if st.button("📄 Generate PDF Report"):

        pdf_path = generate_pdf_report(result)

        with open(pdf_path, "rb") as f:
            st.download_button(
                label="⬇ Download PDF",
                data=f,
                file_name="plant_disease_report.pdf",
                mime="application/pdf"
            )