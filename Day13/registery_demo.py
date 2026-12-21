import asyncio

from mcp_manager import (
       create_tool_registery,
       close_servers,
       run_tool
)

async def main():
       servers = [
              "time-mcp-server/server.py",
              "http://127.0.0.1:8000/mcp"
       ]

       clients, tool_registery = await create_tool_registery(servers)

       try:
              print("Available tools:")
              print("-----------------")
              for tool_name in tool_registery:
                     print(tool_name)
                     print("tool description\n")
                     print(tool_registery[tool_name]["tool"])

              result = await run_tool(
                     tool_registery,
                     "get_weather",
                     {"city": "Delhi"}
              )
              print("Tool Result: ")
              print(result)
       finally:
              await close_servers(clients)

if __name__=="__main__":
       asyncio.run(main())
