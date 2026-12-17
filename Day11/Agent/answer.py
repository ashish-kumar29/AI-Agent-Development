
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm_client = OpenAI(
       base_url= os.getenv("GEMINI_BASE_URL"),
       api_key= os.getenv("GEMINI_API_KEY")
)



def format_answer(state):
       prompt = f"""
The user asked:
{state["user_request"]}
Relevent Previous memeories:
{state["memories"]}
Tasks:
{state["tasks"]}
Actions performed:
{state["actions"]}
Observations:
{state["observations"]}
Intermediate Result:
{state["results"]}
Give the user a natural and concise answer. 
Use relevent previous memories when they help answer the user's question
Do not mention:
-planner
-agent loop
-MCP
-Internal state
-tools
-internal reasoning
"""
       response = llm_client.chat.completions.create(
              model= os.getenv("GEMINI_MODEL"),
              messages= [
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )

       return response.choices[0].message.content.strip()