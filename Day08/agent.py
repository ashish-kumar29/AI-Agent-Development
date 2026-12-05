import asyncio
import os

from openai import OpenAI
from dotenv import load_dotenv
from mcp_client import (
       connect, disconnect, discover_tools, execute_tool
)

# Load configuration
load_dotenv()

# Create AI Client
agent_client = OpenAI(
       base_url=os.getenv("BASE_URL"),
       api_key=os.getenv("API_KEY")
)

async def main():

       # called mcp_client to connect with mcp_server
       client = await connect()

       # get all available tools from server through mcp_client
       tools = await discover_tools(client)
       print()
       print("Available tools")
       print("----------------------")
       for tool in tools:
              print(tool.name)

       # converted tools returned by server to ai friendly data structure
       ai_planner_friendly_tool_descriptions = build_tool_description(tools)
       print(ai_planner_friendly_tool_descriptions) 
       while True:
              # took user request
              user_input = input("\nUser:")

              if user_input.lower()=="quit":
                     print("\nAI: Goodbue! Have a good day")
                     await disconnect()
                     break

              # called Planner ai to get required tool need for the user request
              tool_name = planner(user_input, ai_planner_friendly_tool_descriptions)
              print()
              print("Planner selected: ", 
                     tool_name)

              # called execute_tool to execute the tool from mcp server selected by planner
              result = None 
              if tool_name is not None:
                     result = await execute_tool(
                            client,
                            tool_name
                     )
                     result = result.content[0].text
              print("mcp result after executing tool:", result)

              # generating the prompt to send to assistant ai
              prompt = f"""
The user asked: {user_input}
The tool returned: {result}
Answr the user naturally. Don't add anything from your side in the answer. 
If result is None, then answer it from llm model
"""

              # calling the ai agent to get the response from the agent for user input
              response = agent_client.chat.completions.create(
                     model=os.getenv("MODEL"),
                     messages = [
                            {
                                   "role":"user",
                                   "content": prompt
                            }
                     ]
              )
              print("\nAI: ", response.choices[0].message.content)
       

def build_tool_description(tools):
       descriptions = ""
       for tool in tools:
              descriptions+=f"""
Tool: {tool.name}
Description: {tool.description}
"""
       descriptions+="""
------------------------------
If no tool is required, return: none
Return ONLY the tool name based on User_Request
------------------------------
"""
       return descriptions


def planner(user_input, tool_descriptions):
       prompt = f"""
You are an AI planner.
Available tools
{tool_descriptions}
Instructions:
1. Select the best tool.
2. Reply only with tool name.
3. Do not explain 

User Input: {user_input}
"""
       response = agent_client.chat.completions.create(
              model=os.getenv("MODEL"),
              messages = [
                     {
                            "role":"user",
                            "content":prompt
                     }
              ]
       )
       tool_name = response.choices[0].message.content.strip()
       if tool_name.lower() in {"none", "null", ""}:
              return None
       return tool_name

if __name__ == "__main__":
       asyncio.run(main())