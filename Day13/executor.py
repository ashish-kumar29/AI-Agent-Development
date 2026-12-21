from mcp_manager import run_tool
from mcp_client import execute_tool

# The Agent Loop doesn't directly know how MCP works or what all argument its methods will take.
# It only knows, the agent have state, action to be taken, and mcp client object. 
# Executor file will simply provide method that Agent loop will call to execute the action
async def execute_action(action, state, tool_registery):

       tool_name = action["tool"]
       arguments = action.get("arguments",{})
       ### Get the tool output from mcp client
       result = await run_tool(tool_registery, tool_name, arguments)

       if hasattr(result, "content"):
              ### This check whether the result returned by third party MCP have a content attribute or not
              ### MCP tool results commonly contains their actual output inside content.
              if result.content:
                     ### This will check if content actually contains some value or it is null
                     return result.content[0].text

       ### If no content is present in result then simply convert whatever it is in result to string and return
       return str(result)
