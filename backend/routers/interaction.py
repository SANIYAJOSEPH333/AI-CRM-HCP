from fastapi import APIRouter

router = APIRouter(
    prefix="/interaction",
    tags=["Interaction"]
)


@router.post("/log")
def log_interaction(data: dict):
    return {
        "status": "success",
        "message": "Interaction received successfully",
        "data": data
    }