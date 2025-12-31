import streamlit as st

st.set_page_config(page_title="Log In", layout="centered")

st.title("Log In")

if st.session_state.signup:
    st.success("You have successfully registered! Please log in with your credentials.")
else:

    st.write("Please enter your credentials to log in:")

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button("Log In")

        if submitted:
            if not email or not password:
                st.warning("Please fill in all fields.")
            else:
                st.success(f"You are logged in as {email}")
