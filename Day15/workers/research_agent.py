from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)

def research(task):
       prompt=f"""
You are a Research Agent.
Your job is to research the following task.
Task:
{task}
Provide:
1. Important Concepts
2. Key Facts
3. Relevent Examples
Keep the response concise and useful for another AI agent.
"""
       response = client.chat.completions.create(
              model= os.getenv("GEMINI_MODEL"),
              messages=[
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )

       return response.choices[0].message.content