import time

import streamlit as st
from frontend.api_calls import get_my_posts,delete_post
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

st.title("My Posts")

if not st.session_state.token:
    st.warning("Please login first")
    st.stop()


response = get_my_posts(st.session_state.user_id)
if response.status_code != 200:
    st.error("Could not load posts")
    st.stop()

posts = response.json()

for post in posts:
    st.subheader( post["title"])
    content = post["content"]

    if len(content) > 100:
        st.write(content[:100] + "...")

        with st.expander("Read more"):
            st.write(content)
    else:
        st.write(content)

    col1, col2 = st.columns(2)

    # Edit button
    with col1:
        if st.button("✏️Edit",key=f"edit_{post['id']}"):
            st.session_state.selected_post = post
            st.switch_page("pages/5_Edit_Post.py")

    # Delete button
    with col2:
        if st.button("🗑️Delete",key=f"delete_{post['id']}"):
            result = delete_post(post["id"])
            if result.status_code == 200:
                st.success("Post deleted")
                time.sleep(2)
                st.rerun()
            else:
                st.error(result.text)

    st.divider()
