# The Open Wall

The Open Wall is a community platform where users can create posts, interact with content through likes/dislikes, and manage their own posts through an authenticated interface.

---
## Live Demo

[**The Open Wall**](https://the-open-wall-123.streamlit.app/)

o Frontend: Streamlit Community Cloud
 
o Backend FastAPI: Render (https://the-open-wall.onrender.com/docs)

o Database: Supabase PostgreSQL

Note: The application may take a few moments to respond if the backend is waking up from inactivity on the free hosting tier.

---
## Features

- User Registration
- Secure Login (JWT Authentication)
- Password Hashing using Passlib
- Create Blog Posts
- Edit Posts
- Delete Posts
- View All Posts
- View Individual Posts
- PostgreSQL Database
- Alembic Database Migration
- Streamlit Frontend
- REST API

---

## Tech Stack

Backend

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL
- JWT Authentication
- Passlib
- Pydantic

Frontend

- Streamlit

Testing

- Pytest
- unittest.mock

---

## Architecture

```
            Streamlit
                │
                │ HTTP
                ▼
           FastAPI Backend
                │
                ▼
          SQLAlchemy ORM
                │
                ▼
             PostgreSQL
```

---
## Local Execution commands
### Run Backend

```bash
uvicorn api.main:app --reload
```

Swagger UI

```
http://localhost:8000/docs
```

---

### Run Frontend

```bash
python -m streamlit run frontend/Home.py
```

Output

```bash
http://localhost:8501
```
---


## Future Improvements

- Refresh Tokens
- Email Verification
- Image  Upload
- Search
- Comments
- Redis Cache



