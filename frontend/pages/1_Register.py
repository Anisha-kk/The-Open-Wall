import time

import streamlit as st
from frontend.api_calls import register
from frontend.navigation import go_home_navigator

go_home_navigator()

st.title("Register")

username = st.text_input("Username")
password = st.text_input("Password",type="password")

if st.button("Register"):
    response = register(username,password)
    if response.status_code == 200:
        data = response.json()
        st.session_state.token = (data["access_token"])
        st.session_state.username = (data["username"])
        st.session_state.user_id = (data["user_id"])
        st.success(
            "Registration successful"
        )
        time.sleep(2)
        st.switch_page("pages/3_My_Posts.py")
    else:
        st.error(
            response.json()["detail"]
        )
