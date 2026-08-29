import time

import streamlit as st

#Navigation bar for logged in user
def show_logged_in_navigation():
    col1, col2, col3, col4, col5 = st.columns(
        [8, 2, 2, 2, 2]
    )

    with col2:
        if st.button("🏠 Home", use_container_width=True):
            st.switch_page("Home.py")

    with col3:
        if st.button("✍️ Create Post", use_container_width=True):
            st.switch_page("pages/4_Create_Post.py")

    with col4:
        if st.button("📖 My Posts", use_container_width=True):
            st.switch_page("pages/3_My_Posts.py")

    with col5:
        if st.button("🚪Logout", use_container_width=True):
            st.session_state.clear()
            with st.spinner("Logging out..."):
                time.sleep(2)
            st.switch_page("Home.py")

    st.divider()


#Navigation bar when user is not logged in
def show_navigation():
    col1, col2, col3, col4 = st.columns([8, 2, 2, 2])

    with col2:
        if st.button("🏠 Home", use_container_width=True):
            st.switch_page("Home.py")

    with col3:
        if st.button("🔐 Login", use_container_width=True):
            st.switch_page("pages/2_Login.py")

    with col4:
        if st.button("📝 Register", use_container_width=True):
            st.switch_page("pages/1_Register.py")

def go_home_navigator():
    col1, col2 = st.columns([12, 2])
    with col2:
        if st.button("🏠 Home", use_container_width=True):
            st.switch_page("Home.py")
