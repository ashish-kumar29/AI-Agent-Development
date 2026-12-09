

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
       base_url= os.getenv("GEMINI_BASE_URL"),
       api_key= os.getenv("GEMINI_API_KEY")
)

def build_tool_description(tools):
       descriptions = ""
       for tool in tools:
              descriptions += f"""
Tool:
{tool.name}
Description:
{tool.description}
-----------------------
"""
       return descriptions

def planner(state, tools):
       tool_descriptions = build_tool_description(tools)
       prompt = f"""
You are an AI planner.
Your job is to select the next task 
and the best tool to complete it
User Request:
{state["user_request"]}
Tasks:
{state["tasks"]}
Completed Actions:
{state["actions"]}
Previous Observations:
{state["observations"]}
Intermediate Results:
{state["results"]}
Available tools:
{tool_descriptions}
Instructions:
1. Do not select a completed task
2. Choose the task to pick in proper order
3. Select the best available tool for that task
4. Use previous observations and results
5. If an action failed, reconsider the plan
6. If all tasks completed, return FINISH
7. Return exactly:
ID: <id>
TOOL: <tool>
6. Do not explain the answer
Next Decision:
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
       return response.choices[0].message.content.strip()