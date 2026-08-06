import streamlit as st

def initialize_session():

    if "token" not in st.session_state:
        st.session_state.token = None

    if "user_id" not in st.session_state:
        st.session_state.user_id = None

    if "username" not in st.session_state:
        st.session_state.username = None


def is_logged_in():
    return st.session_state.token is not None
