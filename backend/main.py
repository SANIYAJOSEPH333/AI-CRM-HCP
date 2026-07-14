from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from database.database import engine, Base
from models.interaction import Interaction

from routers.interaction import router as interaction_router
from routers.ai import router as ai_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(interaction_router)
app.include_router(ai_router)

@app.get("/")
def home():
    return {"message": "Backend Working"}