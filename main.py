from fastapi import FastAPI
from app.routes import users, events, bookings
from app.models import Base
from app.database import engine

#SQLAlchemy inspects all the Table objects registered within Base.metadata and generates the necessary SQL to create those tables in the database 
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(events.router)
app.include_router(bookings.router)
