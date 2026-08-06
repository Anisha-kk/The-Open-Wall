#To create the tables - enter python -m database.init_db at the prompt
from database.db import engine
from database.models import Base

Base.metadata.create_all(bind=engine)

print("Database tables created.")