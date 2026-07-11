from fastapi import FastAPI
from sqlalchemy import text

from database.database import engine, Base
from models.interaction import Interaction
from routers.interaction import router as interaction_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM HCP Module"
)

# Include API routes
app.include_router(interaction_router)


@app.get("/")
def home():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database();"))
        db_name = result.scalar()

    return {
        "message": "AI CRM HCP Backend is Running 🚀",
        "database": db_name
    }