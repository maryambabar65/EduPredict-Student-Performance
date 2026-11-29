import streamlit as st

st.set_page_config(
    page_title="EduPredict - Home",
    page_icon="🏠",
    layout="wide"
)

# Login protection
if not st.session_state.get("authenticated", False):
    st.warning("Please log in to access this page.")
    st.stop()

# Page title
st.title("🏠 Welcome to EduPredict")

st.write(
    "Student Academic Performance Prediction System"
)

st.markdown("---")

# Welcome section
st.header("📚 About EduPredict")

st.write(
    "EduPredict is an interactive academic performance system "
    "designed to analyze student information and estimate "
    "academic performance."
)

# Project features
st.markdown("---")
st.header("✨ What You Can Do")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📊 Analyze")
    st.write(
        "View student performance information "
        "and academic statistics."
    )

with col2:
    st.subheader("🤖 Predict")
    st.write(
        "Enter student information and generate "
        "a simulated performance prediction."
    )

with col3:
    st.subheader("📋 History")
    st.write(
        "View previously generated predictions "
        "saved to your account."
    )

# Project objectives
st.markdown("---")
st.header("🎯 Project Objectives")

objectives = [
    "Analyze student academic performance.",
    "Identify important academic factors.",
    "Estimate student performance.",
    "Store prediction history securely.",
    "Support better academic decisions."
]

for objective in objectives:
    st.write("✔️ " + objective)

st.markdown("---")

st.info(
    "Use the Prediction page from the sidebar "
    "to generate a student performance prediction."
)