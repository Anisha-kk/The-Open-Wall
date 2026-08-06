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

Output

```bash
http://localhost:8501
```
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
<img width="1920" height="1080" alt="Screenshot (5094)" src="https://github.com/user-attachments/assets/83c91d23-ce1c-4d61-8cce-b49ffce36faa" />

<img width="1920" height="1080" alt="Screenshot (5095)" src="https://github.com/user-attachments/assets/cb4cef8c-e15f-4143-a090-fc0df1dd4e96" />

<img width="1920" height="1080" alt="Screenshot (5096)" src="https://github.com/user-attachments/assets/9ba87a23-b714-4375-b5fc-4f78223fb6f8" />

<img width="1920" height="1080" alt="Screenshot (5097)" src="https://github.com/user-attachments/assets/2c0ef116-9549-4a50-a1f5-bbc93290ab95" />

<img width="1920" height="1080" alt="Screenshot (5098)" src="https://github.com/user-attachments/assets/2c04b48d-8a67-4006-bae3-a0f9565f4604" />

<img width="1920" height="1080" alt="Screenshot (5099)" src="https://github.com/user-attachments/assets/6e226d05-2b4f-4acc-9be8-369054341aef" />

<img width="1920" height="1080" alt="Screenshot (5100)" src="https://github.com/user-attachments/assets/2cd8961f-ac03-445c-bae4-79abc44a0463" />

## Future Improvements

- Refresh Tokens
- Email Verification
- Image Upload
- Search
- Comments
- Redis Cache



