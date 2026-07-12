from fastapi import APIRouter
from pydantic import BaseModel

from agents.crm_agent import summarize_interaction

router = APIRouter(prefix="/ai", tags=["AI"])


class SummaryRequest(BaseModel):
    text: str


@router.post("/summarize")
def summarize(data: SummaryRequest):
    summary = summarize_interaction(data.text)

    return {
        "summary": summary
    }