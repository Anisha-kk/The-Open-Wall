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
---
## Result 

<img width="1920" height="1026" alt="Screenshot (5094)" src="https://github.com/user-attachments/assets/878fe7e6-7e03-40f6-b2ae-47702170cdf5" />

<img width="1920" height="1017" alt="Screenshot (5095)" src="https://github.com/user-attachments/assets/72ad4f81-54d7-44a8-b6b8-dc83dd2d3022" />

<img width="1920" height="1013" alt="Screenshot (5096)" src="https://github.com/user-attachments/assets/cde1bd4c-0f7d-4043-84f4-8e00d18b8bcf" />

<img width="1920" height="1009" alt="Screenshot (5097)" src="https://github.com/user-attachments/assets/b6beb2aa-d1d5-479a-9ed7-091294099447" />

<img width="1920" height="1005" alt="Screenshot (5098)" src="https://github.com/user-attachments/assets/c1595824-914b-4aec-9fba-22df76e1c314" />

<img width="1920" height="1009" alt="Screenshot (5099)" src="https://github.com/user-attachments/assets/cefad984-c390-4d86-a6ac-917b66e647bb" />

## Future Improvements

- Refresh Tokens
- Email Verification
- Conditions for password
- Image  Upload
- Search
- Comments
- Redis Cache



