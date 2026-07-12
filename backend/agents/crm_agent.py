from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()

# Create Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


def summarize_interaction(text: str):
    response = llm.invoke(
        [
            HumanMessage(
                content=f"Summarize this healthcare professional interaction:\n\n{text}"
            )
        ]
    )

    return response.content