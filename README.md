# The Open Wall

A production-ready blog platform built with FastAPI and Streamlit.

The application provides secure user authentication using JWT, blog CRUD operations, PostgreSQL persistence, database migrations with Alembic, and a Streamlit frontend.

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
- Pytest Unit Tests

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
## Execution commands
### Run Backend

```bash
uvicorn api.main:app --reload
```

Backend

```
http://localhost:8000
```

Swagger

```
http://localhost:8000/docs
```

---

### Run Frontend

```bash
python -m streamlit run frontend/Home.py
```
View Streamlit app in your browser.
    Local URL: http://localhost:8501
---

### Database Migration

Generate migration

```bash
alembic revision --autogenerate -m "Initial migration"
```

Apply migration

```bash
alembic upgrade head
```

---

### Running Tests

```bash
python -m pytest -v
```

## Result 




## Future Improvements

- Refresh Tokens
- Email Verification
- Image Upload
- Search
- Comments
- Redis Cache



