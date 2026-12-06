

from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

from executor import execute_action
from planner import planner
from loop import run_agent_loop
from mcp_client import (
       connect, 
       disconnect,
       discover_tools
)

load_dotenv()

async def main():
       client = await connect()
       tools = await discover_tools(client)

       print()
       print("Avaialble Tools")
       print("------------------------")
       for tool in tools:
              print(tool.name)

       user_request = input("\nUser: ")
       state = await run_agent_loop(user_request, planner, execute_action, format_answer, tools, client)
       print("AI: ",state["final_answer"])
       await disconnect(client)


llm_client = OpenAI(
       base_url= os.getenv("BASE_URL"),
       api_key= os.getenv("API_KEY")
)

def format_answer(state):
       prompt = f"""
The user asked:
{state["user_request"]}
Actions performed:
{state["actions"]}
Observations:
{state["observations"]}
Answer in natural way to user
Do not mention internal planning 
Do not mention state
Do not mention tools
"""
       response = llm_client.chat.completions.create(
              model= os.getenv("MODEL"),
              messages= [
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )

       return response.choices[0].message.content.strip()

if __name__ == "__main__":
       asyncio.run(main())