import time

import streamlit as st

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
    
if st.button("Logout"):

    st.session_state.token = None
    st.session_state.user_id = None
    st.session_state.username = None
    st.success(
        "You have successfully logged out. Thankyou for visiting The Open Wall"
    )
    with st.spinner("Redirecting..."):
        time.sleep(3)
    st.switch_page("Home.py")

