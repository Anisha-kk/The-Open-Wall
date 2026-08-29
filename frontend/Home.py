import streamlit as st
from frontend.session import initialize_session
from frontend.api_calls import get_posts
from frontend.navigation import show_logged_in_navigation,show_navigation

st.set_page_config(
    page_title="The Open Wall Blog App",
    layout="wide"
)

initialize_session()

# Remove selected post if any
st.session_state.pop("selected_post_id", None)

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


st.title("Welcome to The Open Wall")
st.write(""" 
A blog site where you can express your beautiful thoughts on any topic in the world - as long as your content remains 
respectful, constructive, and appropriate. We value freedom of expression while expecting every member of our community to 
maintain courtesy, inclusivity, and decorum in their writing.

Show your thoughts to the world!!!
    Please register if you are a new user. If you are an existing user, please login.

Read the thoughts on our Open Wall here...
""")

#Print all posts
st.markdown("## Posts on our Wall")

response = get_posts()
if response.status_code != 200:
    st.error("Could not load posts")
    st.stop()

posts = response.json()
for post in posts:
    st.subheader(post["title"])
    preview = post["content"]
    if len(preview) > 200:
        preview = preview[:200] + "..."
    st.write(preview)
    #votes_for_post_response = get_post_votes(post["id"])
    #votes_for_post = votes_for_post_response.json()
    st.write(f"👍 {post['likes_count']}   👎 {post['dislikes_count']}")
    if st.button("Read more", key=post["id"]):
        st.session_state.selected_post_id = post["id"]
        st.switch_page("pages/0_View_Post.py")
