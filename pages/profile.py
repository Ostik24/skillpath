import streamlit as st

if not st.session_state.signup:
    st.warning("To save your history of profession paths, please follow:")
    st.page_link("pages/login.py", label="Log in", icon="😉")
    st.page_link("pages/signup.py", label="Register", icon="👤")
else:
    st.header(f"Hey, {st.session_state.name}")
    st.write("Your history:")
    for history in st.session_state.histories:
        st.markdown("---")
        st.markdown(history)
        st.markdown("---")
