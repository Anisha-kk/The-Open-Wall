import time

import streamlit as st
from frontend.api_calls import get_post, click_like,click_dislike, get_user_votes,get_post_votes
from datetime import datetime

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
        #Get current user votes for this post
        with st.spinner():
            votes_response = get_user_votes(st.session_state.selected_post_id,st.session_state.user_id)
            if votes_response.status_code!=200:
                st.error("Error!!!")
                st.stop
        votes = votes_response.json()
        col1, col2 = st.columns(2)
        with col1:
            if votes["user_vote"] == 1:
                button_text = "💔 Remove Like"
            else:
                button_text = "👍 Like"
            if st.button(button_text):
                response = click_like(st.session_state.selected_post_id)
                if response.status_code == 200:
                    st.success(f"Successfully done {button_text}")
                else:
                    st.error("Error!!!")

        with col2:
            if votes["user_vote"] == -1:
                button_text = "↩️ Remove Dislike"
            else:
                button_text = "👎 Dislike"
            if st.button(button_text):
                response = click_dislike(st.session_state.selected_post_id)
                if response.status_code == 200:
                    st.success(f"Successfully done {button_text}")
                else:
                    st.error("Error!!!")
    else:
        st.caption("Login to like or dislike this post.")   

    st.page_link("Home.py", label="← Home")
else:
    st.caption("Please select a post from the Home page!")