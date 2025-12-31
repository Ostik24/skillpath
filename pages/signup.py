import streamlit as st
import sqlite3


def add_user(username, email, password):
    con = sqlite3.connect("users.db")
    cur = con.cursor()
    cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, password))
    con.commit()
    con.close()

def user_exists(username):
    con = sqlite3.connect("users.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cur.fetchone()
    con.close()
    return user is not None

st.title("User Registration")

if st.session_state.signup:
    st.success("You have successfully registered! Please log in with your credentials.")
else:
    st.write("Please fill out the form below to create an account:")

    with st.form("signup_form"):
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")

        submitted = st.form_submit_button("Sign Up")

        if submitted:
            if not username or not email or not password or not confirm_password:
                st.warning("Please fill in all fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            elif user_exists(username):
                st.error("Username already taken. Please choose a different one.")
            else:
                add_user(username, email, password)
                st.session_state.name = username
                st.session_state.signup = True
                st.success(f"Welcome, {username}! You have successfully registered.")