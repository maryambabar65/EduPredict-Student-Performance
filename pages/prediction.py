import streamlit as st
import pandas as pd

from database import save_prediction, get_predictions


st.set_page_config(
    page_title="Student Prediction",
    page_icon="📊",
    layout="wide"
)


# Login protection
if not st.session_state.get("authenticated", False):
    st.warning("Please log in to access this page.")
    st.stop()


st.title("📊 Student Academic Performance Prediction")

st.write(
    "Enter student information to estimate academic performance."
)

st.markdown("---")


# Student Information
st.header("🎓 Student Information")

name = st.text_input(
    "Student Name",
    placeholder="Enter student name"
)

study_time = st.number_input(
    "Weekly Study Hours",
    min_value=1,
    max_value=40,
    value=10,
    step=1
)

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0,
    max_value=100,
    value=75,
    step=1
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0,
    max_value=100,
    value=70,
    step=1
)

assignment = st.selectbox(
    "Assignment Completion",
    ["Completed", "Not Completed"]
)


st.markdown("---")


# Prediction
if st.button("🔮 Predict Performance", use_container_width=True):

    if name.strip() == "":
        st.warning("Please enter student name.")

    else:

        predicted_marks = (
            study_time * 0.5
            + attendance * 0.2
            + previous_marks * 0.3
        )

        if assignment == "Completed":
            predicted_marks += 5

        predicted_marks = min(
            100,
            round(predicted_marks, 2)
        )


        # Performance category
        if predicted_marks >= 80:
            performance = "Excellent"

        elif predicted_marks >= 60:
            performance = "Good"

        else:
            performance = "Needs Improvement"


        # Prediction Result
        st.markdown("---")
        st.subheader("📈 Prediction Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Estimated Marks",
                f"{predicted_marks}/100"
            )

        with col2:
            st.metric(
                "Performance",
                performance
            )


        if performance == "Excellent":
            st.success("Predicted Performance: Excellent")

        elif performance == "Good":
            st.info("Predicted Performance: Good")

        else:
            st.warning(
                "Predicted Performance: Needs Improvement"
            )


        # Save prediction
        save_prediction(
            st.session_state.user_id,
            name.strip(),
            study_time,
            attendance,
            previous_marks,
            assignment,
            predicted_marks,
            performance
        )

        st.success("✅ Prediction saved successfully!")

        st.caption(
            "Note: This is a simulated prediction, "
            "not a trained ML model."
        )


# Prediction History
st.markdown("---")

st.header("📋 Prediction History")

records = get_predictions(
    st.session_state.user_id
)


if records:

    history = pd.DataFrame(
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

    st.dataframe(
        history,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No prediction history available yet."
    )