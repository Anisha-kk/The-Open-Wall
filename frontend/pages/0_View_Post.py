import time

import streamlit as st
from frontend.api_calls import get_post, click_like,click_dislike, get_user_votes,get_post_votes
from datetime import datetime
from frontend.navigation import show_logged_in_navigation,show_navigation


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

#Defining the fragment for rerun
@st.fragment
def vote_section(post_id, user_id):
    votes_response = get_user_votes(post_id, user_id)
    if votes_response.status_code != 200:
        st.error("Could not load vote.")
        st.stop()
    user_vote = votes_response.json()["user_vote"]
    col1, col2 = st.columns(2)
    with col1:
        button_text = (
            "💔 Remove Like"
            if user_vote == 1
            else "👍 Like"
        )
        if st.button(button_text):
            click_like(post_id)
            st.rerun(scope="fragment")
    with col2:
        button_text = (
            "↩️ Remove Dislike"
            if user_vote == -1
            else "👎 Dislike"
        )
        if st.button(button_text):
            click_dislike(post_id)
            st.rerun(scope="fragment")

#Display full content of selected posts if any 
if "selected_post_id" in st.session_state:
    with st.spinner():
        full_post_response = get_post(st.session_state.selected_post_id)
        if full_post_response.status_code != 200:
            st.error("Could not load post")
            st.stop() 
    full_post = full_post_response.json()
    st.title(full_post["title"])
    st.write(
        f"✍️ {full_post['author']}"
    )
    created_time = full_post["created_at"]
    dt = datetime.fromisoformat(created_time)
    formatted_time = dt.strftime("%d %B %Y, %I:%M %p")
    st.write(f"Created on:{formatted_time} IST")
    st.divider()
    st.write(full_post["content"])

    #Only logged in users can like or dislike
    if st.session_state.get("token"):
        with st.spinner():
            vote_section(
            st.session_state.selected_post_id,
            st.session_state.user_id
            )
    else:
        st.caption("Login to like or dislike this post.")   

    st.page_link("Home.py", label="← Home")
else:
    st.caption("Please select a post from the Home page!")