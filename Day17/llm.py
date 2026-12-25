from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model=os.getenv("MODEL"),
    # custom_openai=True,
    # base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

manager_llm = LLM(
    model=os.getenv("MODEL"),
    # custom_openai=True,
    # base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)
