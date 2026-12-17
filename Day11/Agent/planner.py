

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
Relevent Previous memeories:
{state["memories"]}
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
4. Use previous observations, relevemnt memories and results
5. If an action failed, reconsider the plan
6. If all tasks completed, return FINISH
7. Return exactly:
ID: <id>
TOOL: <tool>
6. Do not explain the answer

Rule:
1. IF the request can be answered directly using conversational memory, standard knowledge or if tasks list is empty or None, respond only with: FINISH
2. Never output "TOOL: none" or invent tool name or none or NONE. If no valid tool from available tools is needed, respond only with: FINISH 
3. IF a tool is required to finish pending task, respond strictly in this format except 2nd rule come:
ID: <id>
TOOL: <exact tool name from the available tool>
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