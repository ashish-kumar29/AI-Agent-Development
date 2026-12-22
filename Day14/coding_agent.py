from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)


def write_code(task, research, feedback=""):
       prompt=f"""
       You are a coding agent. Write python code based on task and research.
       Task:
       {task}
       Research:
       {research}
       Previous Reviewer Feedback:
       {feedback}
       If reviewer feedback is provided, correct the identified problems.
       Return:
       1. Short Explanation
       2. Complete Python code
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