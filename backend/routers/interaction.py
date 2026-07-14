from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from models.interaction import Interaction
from schemas.interaction import InteractionCreate

router = APIRouter(
    prefix="/interaction",
    tags=["Interaction"]
)

# ---------------- CREATE ----------------
@router.post("/log")
def log_interaction(
    data: InteractionCreate,
    db: Session = Depends(get_db)
):
    interaction = Interaction(
        doctor_name=data.doctor_name,
        hospital=data.hospital,
        speciality=data.speciality,
        interaction_date=data.interaction_date,
        products_discussed=data.products_discussed,
        meeting_notes=data.meeting_notes,
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    return {
        "status": "success",
        "message": "Interaction saved successfully",
        "id": interaction.id
    }


# ---------------- READ ----------------
@router.get("/all")
def get_all_interactions(db: Session = Depends(get_db)):
    return db.query(Interaction).all()


# ---------------- UPDATE ----------------
@router.put("/update/{interaction_id}")
def update_interaction(
    interaction_id: int,
    data: InteractionCreate,
    db: Session = Depends(get_db)
):
    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction is None:
        return {
            "status": "error",
            "message": "Interaction not found"
        }

    interaction.doctor_name = data.doctor_name
    interaction.hospital = data.hospital
    interaction.speciality = data.speciality
    interaction.interaction_date = data.interaction_date
    interaction.products_discussed = data.products_discussed
    interaction.meeting_notes = data.meeting_notes

    db.commit()
    db.refresh(interaction)

    return {
        "status": "success",
        "message": "Interaction updated successfully",
        "data": interaction
    }


# ---------------- DELETE ----------------
@router.delete("/delete/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction is None:
        return {
            "status": "error",
            "message": "Interaction not found"
        }

    db.delete(interaction)
    db.commit()

    return {
        "status": "success",
        "message": "Interaction deleted successfully"
    }