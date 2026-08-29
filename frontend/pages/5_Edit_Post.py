import time

import streamlit as st
from frontend.api_calls import update_post
from frontend.navigation import show_logged_in_navigation,show_navigation


if not st.session_state.token:
    st.warning("Please login first")
    st.stop()

if not st.session_state.selected_post:
    st.warning("Please select a post to edit")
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

st.title("Edit Post")

post = st.session_state.selected_post
post_id = post["id"]

# --------------------
# Edit Post
# --------------------
st.subheader("Edit Post")
#Change title if required
title = st.text_input("Title",value=post["title"],key=f"title_{post['id']}")
#Change content if required
content = st.text_area("Content",value=post["content"],key=f"content_{post['id']}")

if st.button("Update",key=f"update_{post['id']}"):
    response = update_post(post_id,title,content)
    if response.status_code == 200:
        st.success("Post updated successfully")
        st.session_state.selected_post = None #Removing selected post
        with st.spinner("Redirecting..."):
            time.sleep(2)
        st.switch_page("pages/3_My_Posts.py")
    else:
        st.error(response.text)

if st.button("Cancel"):
    st.session_state.selected_post = None #Removing selected post
    st.switch_page("pages/3_My_Posts.py")

