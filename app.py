import streamlit as st
import json
from main import process_file

st.title("🚗 Insurance Claims Processing Agent")

uploaded_file = st.file_uploader("Upload FNOL PDF", type=["pdf"])

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    result = process_file("temp.pdf")

    st.subheader("📊 Extracted Data")
    st.json(result)