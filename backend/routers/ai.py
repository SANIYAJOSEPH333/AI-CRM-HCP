from fastapi import APIRouter
from pydantic import BaseModel

from ai.langgraph_agent import run_ai

router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"]
)


class AIRequest(BaseModel):
    query: str


@router.post("/chat")
def chat(request: AIRequest):
    response = run_ai(request.query)

    return {
        "response": response
    }