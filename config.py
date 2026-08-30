import os
from dotenv import load_dotenv
'''
To allow:
Local development using secret.env
Production or Docker deployments using injected environment variables without modifying the code.
'''

load_dotenv("secret.env")
DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")
BASE_URL = os.getenv("BASE_URL")