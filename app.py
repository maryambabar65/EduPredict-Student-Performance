import streamlit as st

from database import create_database
from auth import signup, login
from dashboard import show_dashboard

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# Create database
create_database()

# Login session
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Login and Signup
if not st.session_state.authenticated:

    st.title("🎓 Student Performance System")

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        st.subheader("Login")

        email = st.text_input("Email", key="login_email")
        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):
            success, result = login(email, password)

            if success:
                st.session_state.authenticated = True
                st.session_state.user_id = result["id"]
                st.session_state.username = result["username"]
                st.rerun()
            else:
                st.error(result)

    with tab2:
        st.subheader("Create Account")

        username = st.text_input("Username", key="signup_username")
        new_email = st.text_input("Email", key="signup_email")
        new_password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        if st.button("Sign Up"):
            success, message = signup(
                username,
                new_email,
                new_password
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    st.stop()

# Display dashboard after login
show_dashboard()

# Logout
if st.sidebar.button("Logout"):
    st.session_state.authenticated = False
    st.session_state.username = ""
    st.rerun()
