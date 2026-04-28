import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
from src.analysis import average_marks, top_students, pass_fail

st.set_page_config(page_title="Student Dashboard", layout="centered")

st.title("📊 Student Performance Analysis")

# Upload file
file = st.file_uploader("Upload CSV File", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.subheader("📁 Dataset")
    st.dataframe(df)

    # Average marks
    st.subheader("📊 Average Marks")
    avg = average_marks(df)
    st.bar_chart(avg)

    # Top students
    st.subheader("🏆 Top Students")
    st.dataframe(top_students(df))

    # Pass/Fail
    st.subheader("✅ Pass / ❌ Fail")
    st.dataframe(pass_fail(df))

else:
    st.info("Upload a CSV file to begin.")