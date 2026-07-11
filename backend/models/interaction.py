from sqlalchemy import Column, Integer, String, Date
from database.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String, nullable=False)
    hospital = Column(String)
    speciality = Column(String)
    interaction_date = Column(Date)
    products_discussed = Column(String)
    meeting_notes = Column(String)