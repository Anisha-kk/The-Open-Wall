import time

from fastapi import requests
import streamlit as st
from frontend.api_calls import register
from frontend.data_validation import data_valid
from frontend.navigation import go_home_navigator

go_home_navigator()

st.title("Register")

username = st.text_input("Username")
email = st.text_input("Email")
password = st.text_input("Password: Min 8 characters",type="password")

if st.button("Register"):
    validation_response = data_valid(username,password,email)
    if validation_response!="Valid":
        st.error(validation_response)
        st.stop()
    if len(password)<8:
        st.error("Password should have 8 or more characters!!!")
        st.stop()
    response = register(username,password,email)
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
        try:
            detail = response.json().get("detail", "Registration failed")
        except:
            detail = f"Backend error ({response.status_code}): {response.text}"
        st.error(detail)