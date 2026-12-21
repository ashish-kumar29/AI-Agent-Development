

from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

from executor import execute_action
from planner import planner
from loop import run_agent_loop
from mcp_manager import (
       create_tool_registery,
       close_servers,
       run_tool
)

load_dotenv()

async def main():
       servers = [
              "time-mcp-server/server.py",
              "http://127.0.0.1:8000/mcp"
       ]
       clients, tool_registery = await create_tool_registery(servers)
       tools = [
              entry["tool"]
              for entry in tool_registery.values()
       ]
       print()
       print("Avaialble Tools")
       print("------------------------")
       for tool in tools:
              print(tool.name)

       user_request = input("\nUser: ")
       state = await run_agent_loop(user_request, planner, execute_action, format_answer, tools, tool_registery)
       print("AI: ",state["final_answer"])
       await close_servers(clients)


llm_client = OpenAI(
       base_url= os.getenv("GEMINI_BASE_URL"),
       api_key= os.getenv("GEMINI_API_KEY")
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
              model= os.getenv("GEMINI_MODEL"),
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