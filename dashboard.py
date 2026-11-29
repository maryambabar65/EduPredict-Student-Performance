import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_predictions


def show_dashboard():

    st.markdown("""
    <style>
    .block-container {
        padding-top: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E5E7EB;
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("🎓 EduPredict")
    st.caption("STUDENT PERFORMANCE ANALYTICS")

    st.markdown("---")

    # Get current user's predictions
    records = get_predictions(st.session_state.user_id)

    # Convert database records into DataFrame
    if records:
        data = pd.DataFrame(
            records,
            columns=[
                "Student Name",
                "Study Hours",
                "Attendance",
                "Previous Marks",
                "Predicted Marks",
                "Performance",
                "Date"
            ]
        )

    else:
        data = pd.DataFrame(
            columns=[
                "Student Name",
                "Study Hours",
                "Attendance",
                "Previous Marks",
                "Predicted Marks",
                "Performance",
                "Date"
            ]
        )

    # Dashboard Overview
    st.subheader("Dashboard Overview")

    total_predictions = len(data)

    if total_predictions > 0:
        average_marks = round(
            data["Predicted Marks"].mean(),
            2
        )

        pass_count = (
            data["Predicted Marks"] >= 50
        ).sum()

        pass_rate = round(
            (pass_count / total_predictions) * 100,
            1
        )

    else:
        average_marks = 0
        pass_rate = 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        total_predictions
    )

    col2.metric(
        "Average Marks",
        average_marks
    )

    col3.metric(
        "Pass Rate",
        f"{pass_rate}%"
    )

    col4.metric(
        "Predictions",
        total_predictions
    )

    st.markdown("---")

    # Charts
    if total_predictions > 0:

        left, right = st.columns(2)

        with left:

            st.subheader("📊 Student Performance")

            fig = px.bar(
                data,
                x="Student Name",
                y="Predicted Marks",
                color="Predicted Marks",
                range_y=[0, 100],
                title="Predicted Marks by Student"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            st.subheader("📈 Performance Distribution")

            performance_data = (
                data["Performance"]
                .value_counts()
                .reset_index()
            )

            performance_data.columns = [
                "Performance",
                "Students"
            ]

            fig2 = px.pie(
                performance_data,
                names="Performance",
                values="Students",
                hole=0.5,
                title="Student Performance"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    else:

        st.info(
            "No predictions available yet. "
            "Go to the Prediction page to create one."
        )

    st.markdown("---")

    # Student Records
    st.subheader("👩‍🎓 Student Records")

    if total_predictions > 0:

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No student records available yet.")

    st.success("Dashboard loaded successfully!")