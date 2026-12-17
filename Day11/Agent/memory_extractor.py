import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)

def extract_memory(user_message, assistant_message):
       prompt=f"""
You are a memory extraction system.
Read the conversation properly and determine whether it contains useful long term information about the user.
User:
{user_message}
Assistant:
{assistant_message}
Store only the useful information if it is useful for future conversations
Useful informations includes:
- important user facts
- important contents like passwords etc
- preferences
- interests
- goals
- skills
- projects
Do not store:
- temprory questions
-current time
- random calculations
- one-time requests
- tool results
- casual conversations

If useful information exists,
return ONLY the fact that should be remembered,
If there is nothing useful then simply return: NONE
"""
       response = client.chat.completions.create(
              model=os.getenv("GEMINI_MODEL"),
              messages=[
                     {
                            "role": "system",
                            "content": "You extract useful long term memories." 
                     },
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )
       return response.choices[0].message.content.strip()