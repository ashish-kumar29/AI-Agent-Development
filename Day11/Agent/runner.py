

from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

from memory import create_database
from answer import format_answer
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
       print("AI assistant starteds")
       create_database()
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


if __name__ == "__main__":
       asyncio.run(main())