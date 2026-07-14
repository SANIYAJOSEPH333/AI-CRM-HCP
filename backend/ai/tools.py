from sqlalchemy.orm import Session
from database.database import SessionLocal
from models.interaction import Interaction


def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()


def log_interaction_tool(
    doctor_name,
    hospital,
    speciality,
    interaction_date,
    products_discussed,
    meeting_notes,
):
    db = SessionLocal()

    interaction = Interaction(
        doctor_name=doctor_name,
        hospital=hospital,
        speciality=speciality,
        interaction_date=interaction_date,
        products_discussed=products_discussed,
        meeting_notes=meeting_notes,
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    db.close()

    return f"Interaction saved successfully with ID {interaction.id}"


def get_all_interactions_tool():
    db = SessionLocal()

    interactions = db.query(Interaction).all()

    result = []

    for i in interactions:
        result.append(
            {
                "id": i.id,
                "doctor_name": i.doctor_name,
                "hospital": i.hospital,
                "speciality": i.speciality,
                "interaction_date": str(i.interaction_date),
                "products_discussed": i.products_discussed,
                "meeting_notes": i.meeting_notes,
            }
        )

    db.close()

    return result