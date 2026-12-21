from mcp_client import (
       connect,
       disconnect,
       discover_tools,
       execute_tool
)

async def create_tool_registery(servers):
       clients=[]
       tool_registery = {}
       for server in servers:
              client = await connect(server)
              clients.append(client)
              tools = await discover_tools(client)
              for tool in tools:
                     tool_registery[tool.name]={
                            "client": client,
                            "tool": tool
                     }
       return clients, tool_registery

async def close_servers(clients):
       for client in clients:
              await disconnect(client)


async def run_tool(tool_registery, tool_name, arguments):
       entry = tool_registery.get(tool_name)
       print("entry:",entry)
       if entry is None:
              raise ValueError(f"Tool {tool_name} not present")
       result = await execute_tool(entry["client"], tool_name, arguments)
       return result