

import json

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
       base_url= os.getenv("BASE_URL"),
       api_key= os.getenv("API_KEY")
)

def build_tool_description(tools):
       descriptions = ""
       for tool in tools:
              descriptions += f"""
Tool:
{tool.name}
Description:
{tool.description}
Tool Schema"
{tool.input_schema}
-----------------------
"""
       return descriptions

def planner(state, tools):
       tool_descriptions = build_tool_description(tools)
       prompt = f"""
You are an AI planner.
Your job is to decide only the next action
User Request:
{state["user_request"]}
Completed Actions:
{state["actions"]}
Previous Observations:
{state["observations"]}
Available tools:
{tool_descriptions}
Instructions:
1. Choose only one next action
2. Never repeat an action that has already been completed
3. Use the observation to decide what is still required
4. If the user request has been completelt satisfied, then return FINISH
5. Return only valid json 
6. Do not explain the answer
Use exactly this format:
{{
       "tool":"tool_name",
       "arguments":{{
              "argument_name":"argument_value"
       }}
}}
For FINISH, return:
{{
       "tool":"FINISH",
       "argument":{{}}
}}
"""
       response = client.chat.completions.create(
              model= os.getenv("MODEL"),
              messages=[
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )
       result = response.choices[0].message.content.strip()
       
       return json.loads(result) 