from pathlib import Path
from dotenv import load_dotenv

from langchain_groq import ChatGroq

from database.database import SessionLocal
from models.interaction import Interaction

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)


def get_context():
    db = SessionLocal()

    interactions = db.query(Interaction).all()

    if not interactions:
        db.close()
        return "No interactions found."

    context = ""

    for i in interactions:
        context += f"""
Doctor: {i.doctor_name}
Hospital: {i.hospital}
Speciality: {i.speciality}
Date: {i.interaction_date}
Products: {i.products_discussed}
Meeting Notes: {i.meeting_notes}

"""

    db.close()

    return context


def run_ai(query: str):

    context = get_context()

    prompt = f"""
You are an AI CRM Assistant.

Below are all doctor interactions.

{context}

User Question:
{query}

Answer ONLY using the interaction data above.
"""

    response = llm.invoke(prompt)

    return response.content