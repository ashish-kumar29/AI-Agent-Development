

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm_client = OpenAI(
       base_url= os.getenv("BASE_URL"),
       api_key= os.getenv("API_KEY")
)

def format_answer(state):
       prompt = f"""
The user asked:
{state["user_request"]}
Actions performed:
{state["actions"]}
Observations:
{state["observations"]}
Answer in natural way to user
Do not mention internal planning 
Do not mention state
Do not mention tools
"""
       response = llm_client.chat.completions.create(
              model= os.getenv("MODEL"),
              messages= [
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )

       return response.choices[0].message.content.strip()
