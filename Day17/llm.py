from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model=(
        os.getenv("MODEL")
        if os.getenv("MODEL", "").startswith("gemini/")
        else f"gemini/{os.getenv('MODEL')}"
    ),
    api_key=os.getenv("API_KEY")
)
