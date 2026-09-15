import os

import requests
import streamlit as st

#BASE_URL = "http://localhost:8000"
BASE_URL = st.secrets["BASE_URL"]#FRom streamlit secrets
"""
CALLS AND RETURNS THE API RESULTS
"""
def get_headers():
    token = st.session_state.get("token")
    if token:
        return {
            "Authorization": f"Bearer {token}"
        }
    return {}

def register(username, password,email):
    return requests.post(
        f"{BASE_URL}/register",
        json={
            "username": username,
            "email":email,
            "password": password
        }
    )

def login(username, password):
    return requests.post(
        f"{BASE_URL}/login",
        json={
            "username": username,
            "password": password
        }
    )

def get_posts():
    return requests.get(
        f"{BASE_URL}/posts"
    )

def get_post(post_id):
    post= requests.get(
        f"{BASE_URL}/posts/{post_id}"
    )
    return post

def create_post(title, content):
    return requests.post(
        f"{BASE_URL}/posts",
        json={
            "title": title,
            "content": content
        },
        headers=get_headers()
    )

def get_my_posts(user_id):
    return requests.get(
        f"{BASE_URL}/users/{user_id}/posts",
        headers=get_headers()
    )

def update_post(post_id, title, content):
    return requests.put(
        f"{BASE_URL}/posts/{post_id}",
        json={
            "title": title,
            "content": content
        },
        headers=get_headers()
    )

def delete_post(post_id):
    return requests.delete(
        f"{BASE_URL}/posts/{post_id}",
        headers=get_headers()
    )

def click_like(post_id):
    return requests.post(
        f"{BASE_URL}/posts/{post_id}/like",
        headers=get_headers()
    )

def click_dislike(post_id):
    return requests.post(
        f"{BASE_URL}/posts/{post_id}/dislike",
        headers=get_headers()
    )

def get_user_votes(post_id,user_id):
    return requests.get(
        f"{BASE_URL}/posts/{post_id}/{user_id}/votes",
        headers=get_headers()
    )

def get_post_votes(post_id):
    return requests.get(
            f"{BASE_URL}/posts/{post_id}/votes",
            headers=get_headers()
        )