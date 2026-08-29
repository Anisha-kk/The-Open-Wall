import time

import streamlit as st
from frontend.api_calls import create_post
from frontend.navigation import show_logged_in_navigation,show_navigation



if not st.session_state.token:
    st.warning("Please login first")
    st.stop()

if st.session_state.get("token"):
    st.markdown(
        f"""
        <div style="
            display:flex;
            justify-content:flex-end;
            font-size:16px;">
            👤 {st.session_state.username}
        </div>
        """,
        unsafe_allow_html=True
    )
    show_logged_in_navigation()
else:
    show_navigation()

st.title("Create Post")

title = st.text_input("Title")
content = st.text_area("Content")

if st.button("Publish"):
    response = create_post(title,content)
    if response.status_code == 200:
        st.success("Post created")
        with st.spinner("Redirecting..."):
            time.sleep(3)
        st.switch_page("pages/3_My_Posts.py")
    else:
        st.error(response.text)

if st.button("Cancel"):
    st.switch_page("pages/3_My_Posts.py")
