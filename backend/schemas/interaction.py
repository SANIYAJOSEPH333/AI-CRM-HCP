from pydantic import BaseModel
from datetime import date


class InteractionCreate(BaseModel):
    doctor_name: str
    hospital: str
    speciality: str
    interaction_date: date
    products_discussed: str
    meeting_notes: str