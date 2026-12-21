from pathlib import Path
from fastmcp import Client


async def connect(server):
       """Connect to the MCP Server"""
       server_path = Path(__file__).parent / server
       client = Client(server)
       await client.__aenter__()
       print(f"Connected to {server}.")
       return client

async def disconnect(client):
       """Close the MCP connection"""
       await client.__aexit__(
              None,
              None,
              None
       )

async def discover_tools(client):
       """Retrieve all tools from the server."""
       tools = await client.list_tools()
       return tools

async def execute_tool(
              client,
              tool_name,
              arguments = None
):
       """Execute a tool."""
       if arguments is None:
              arguments={}
       result = await client.call_tool(
              tool_name,
              arguments
       )
       return result