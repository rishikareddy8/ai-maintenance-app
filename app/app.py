# app/app.py

import streamlit as st
import os
import sys

# ✅ Fix path so it can import from ../utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.predict import predict_issue

# ✅ Streamlit App Config
st.set_page_config(page_title="AI Maintenance Classifier", layout="centered")
st.title("🔧 AI Maintenance Issue Classifier")

st.markdown("""
Upload an image of the issue (**plumbing, electrical, or civil**),  
and the model will auto-classify it and assign the appropriate technician.
""")

# ✅ Upload Section
uploaded_file = st.file_uploader("Upload an issue image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="📷 Uploaded Image", use_column_width=True)

    # ✅ Save temporarily
    with open("temp.jpg", "wb") as f:
        f.write(uploaded_file.read())

    with st.spinner("🔍 Classifying..."):
        label, confidence = predict_issue("temp.jpg")

    # ✅ Show results
    st.success(f"🛠️ Issue Type: **{label.upper()}** ({confidence * 100:.2f}% confidence)")

    # ✅ Technician assignment logic
    technician_map = {
        "plumbing": "Rahul (Plumber)",
        "electrical": "Anjali (Electrician)",
        "civil": "Naveen (Technician)"
    }
    technician = technician_map.get(label, "No technician found")

    st.info(f"👷 Assigned Technician: **{technician}**")

    # ✅ Status update (non-functional placeholder)
    st.selectbox("📌 Update Issue Status", ["Open", "In Progress", "Resolved"])
