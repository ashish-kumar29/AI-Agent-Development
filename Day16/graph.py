from langgraph.graph import (
       StateGraph,
       START,
       END
)
from langgraph.checkpoint.memory import InMemorySaver

from agent.executor import execute_action
from agent.state import AgentState
from agent.planner import planner
from agent.runner import format_answer

checkpointer = InMemorySaver()

def create_planner_node(tools):

       def planner_node(state: AgentState):
              print("\nPlanner started:")
              action = planner(state, tools)

              print("\n Action selected:")
              print(action)

              return {
                     "action": action,
                     "finished": action == "FINISH"
              }
       return planner_node

def approval_node(state: AgentState):
       print("Approval node started")
       decision = input(
              f"Approve tool '{state['action']}'? (yes/no): "
       ).strip().lower()
       return {
              "approval": decision
       }

def create_tool_node(client):
       async def tool_node(state: AgentState):

              print("Tool node started:")
              action = state["action"]

              observation = await execute_action(action, state, client)

              print("\n Tool Observations:")
              print(observation)

              return {
                     "observations": (
                            state["observations"]
                            +[
                                   {
                                          "step": state["current_step"],
                                          "action": state["action"],
                                          "observation": observation
                                   }
                            ]
                     ),
                     "actions":(
                            state["action"]+action
                     ),
                     "current_step": state["current_step"]+1
              }
       return tool_node

def answer_node(state: AgentState):
       print("Answer node started")
       answer = format_answer(state)

       print("\n Answer Created:")
       print(answer)

       return {
              "final_answer": answer,
              "finished": True
       }

def route_after_planner(state: AgentState):
       if state["action"]=="FINISH":
              return "finish"
       return "approval"

def route_after_approval(state: AgentState):
       if state["approval"] == "yes":
              return "approved"
       return "rejected"

def route_after_tool(state: AgentState):
       if state["current_step"]>= state["max_steps"]:
              return "stop"
       return "continue"



def build_graph(tools, client):
       builder = StateGraph(AgentState)

       planner_node = create_planner_node(tools)

       tool_node = create_tool_node(client)
       
       builder.add_node(
              "planner",
              planner_node
       )

       builder.add_node(
              "tool",
              tool_node
       )

       builder.add_node(
              "format_answer",
              answer_node
       )

       builder.add_node(
              "approval",
              approval_node
       )

       builder.add_edge(
              START,
              "planner"
       )

       builder.add_conditional_edges(
              "planner",
              route_after_planner,
              {
                     "approval":"approval",
                     "finish":"format_answer" 
              }
       )

       builder.add_conditional_edges(
              "approval",
              route_after_approval,
              {
                     "approved":"tool",
                     "rejected":"format_answer" 
              }
       )

       builder.add_conditional_edges(
              "tool",
              route_after_tool,
              {
                     "continue":"planner",
                     "stop": "format_answer"
              }
       )

       builder.add_edge(
              "format_answer",
              END
       )

       return builder.compile(checkpointer = checkpointer)
