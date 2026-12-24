import asyncio
from langgraph.types import Command

from mcp_client import (
       connect,
       disconnect,
       discover_tools
)

from graph import build_graph

async def main():

       client = await connect()

       tools = await discover_tools(client)

       print("\nAvailable tools:")
       print("-----------")

       for tool in tools:
              print(tool.name)

       graph = build_graph(tools, client)

       user_request = input("\nUser: ")
       initial_state = {
              "user_request": user_request,
              "current_step": 0,
              "max_steps": 5,
              "actions": [],
              "observations": [],
              "finished": False,
              "final_answer": "",
              "action":"",
              "approval": ""
       }
       config = {
              "configurable": {
                     "thread_id": "demo-1"
              }
       }
       result = await graph.ainvoke(initial_state, config)

       while True:

              interrupts = result.get("__interrupt__")
              if not interrupts:
                     break

              interrupt_data = interrupts[0].value
              print("\n=========================")
              print("Human Approval required")
              print("\n=========================")

              print(interrupt_data["message"])
              print("Tool:", interrupt_data["action"])

              decision = input(
                     "\nApprove? (yes/no):"
              ).strip().lower()
              result = await graph.ainvoke(
                     Command(resume=decision),
                     config
              )

       print("\nFinal State:")
       print("-------------")
       print(result)
       await disconnect(client)

if __name__=="__main__":
       asyncio.run(main())