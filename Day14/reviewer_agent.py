import json

from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)


def review_code(task, code):
       prompt=f"""
You are a reviewer agent. Review the following solution.
Task:
{task}
Code:
{code}
Check:
1. Correctness
2. Python Syntax
3. Logic
4. Missing Issues
5. Possible Impprovement
Return only valid json
Use exactly this format:
{{
       "status": "approved",
       "feedback":"The solution is correct."
}}
OR:
{{
       "status":"needs_revision",
       "feedback": "Explain what needs to be changed."
}}
Use "approved" only when soultion is accepatable.
Use "needs_revision" when the solution required correction. 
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
       result = response.choices[0].message.content.strip()
       return json.loads(result)