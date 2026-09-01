import os
from dotenv import load_dotenv
import streamlit as st
'''
To allow:
Local development using secret.env
Production or Docker deployments using injected environment variables without modifying the code.
'''

load_dotenv("secret.env")

def get_config(key):
    # First check normal environment variables
    value = os.getenv(key)

    if value:
        return value

    # Then check Streamlit secrets
    try:
        if key in st.secrets:
            return st.secrets[key]
    except Exception:
        pass

    return None


DATABASE_URL = get_config("DATABASE_URL")
SECRET_KEY = get_config("SECRET_KEY")
BASE_URL = get_config("BASE_URL")

