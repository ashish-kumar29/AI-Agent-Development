
import os

from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
       base_url=os.getenv("BASE_URL"),
       api_key=os.getenv("API_KEY")
)

def choose_tool(user_request):
       print(user_request)
       planner_prompt = f"""
       You are an AI planner.
       User_Request: {user_request}

       Available tools:
       1. get_current_time
       Use when the user ask for the current time or date.

       2. roll_dice
       Use when user ask to roll a dice.

       3. generate_password
       Use when user want to create new password.

       4. If no tool is required, return:
       none
       Return ONLY the tool name based on User_Request

       """
       print(planner_prompt)
       # return
       response = client.chat.completions.create(
              model = os.getenv("MODEL"),
              messages = [
                     {
                            "role": "system",
                            "content":"You are an AI Planner"
                     },
                     {
                            "role": "user",
                            "content":planner_prompt
                     }
              ]
       )
       return response.choices[0].message.content.strip()