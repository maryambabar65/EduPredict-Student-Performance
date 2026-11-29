
import streamlit as st

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)
# Login protection
if not st.session_state.get("authenticated", False):
    st.warning("Please log in to access this page.")
    st.stop()

st.title("ℹ️ About Our Project")

st.markdown("---")

st.header("Student Academic Performance Prediction System")

st.write("""
Our project focuses on understanding and predicting
students' academic performance using Machine Learning.

The system aims to analyze academic information
and estimate student performance.
""")

st.subheader("Project Goals")

st.write("""
1. Analyze student academic data.
2. Identify factors related to academic performance.
3. Predict students' final marks.
4. Help understand academic progress.
""")

st.subheader("Technologies Used")

st.write("""
- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SQLite Database
""")

st.success("About page is working successfully!")
