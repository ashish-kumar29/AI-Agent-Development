from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)

def decompose_task(user_request):

       prompt = f"""
You are an AI Task Planner. Break the user's request into independently executable tasks.

Rules:
1. Create only tasks necessary to fulfill the user's request.
2. Put tasks in the correct execution order.
3. Each task must represent one independent user-level action or outcome.
4. Treat each action as atomic. Do not break an action into its internal implementation steps.
5. Never create separate tasks for determining parameters, choosing defaults, preparing inputs, executing an action, or displaying its result.
6. If an action can be completed by a single tool call, represent it as ONE task.
7. Use reasonable defaults when the user does not specify optional parameters.
8. Split tasks only when the user requests multiple distinct actions or outcomes.
9. Each task should be a short action-oriented sentence.
10. Return one task per line.
11. Do not number the tasks.
12. Do not explain anything.
CRITICAL RULES:
Return NO tasks (or "NONE") if the user request belongs to any of the following cateogories:
1. Greeting or casual conversation (e.g., "hi", "hello", "how are you")
2. Introduction or personal details (e.g, "My name is ashish", "I live in India")
3. Memory questions about past interactions (e.g., "What is my name?", "What did we discuss earlier")
4. General Knowledge or Q&A questions that can be answered directly without tools ( e.g., "What is Machine Learning")


Examples:
User Request: Generate a password
Generate a password.

User Request: Generate a password of 16 characters
Generate a 16-character password.

User Request: Tell me the current date
Get the current date and time.

User Request: Roll a dice
Roll a six-sided dice.

User Request: Generate a password and tell current date and then roll a dice
Generate a password.
Get the current date and time.
Roll a six-sided dice.

User Request:
{user_request}
"""


       response = client.chat.completions.create(
              model=os.getenv("GEMINI_MODEL"),
              messages=[
                     {
                            "role":"system",
                            "content": "You are an AI Task Planner"
                     },
                     {
                            "role":"user",
                            "content":prompt
                     }
              ]
       )
       result = response.choices[0].message.content.strip()
       tasks = []
       for line in result.splitlines():
              line = line.strip()
              if line:
                     tasks.append(line)
       return tasks
