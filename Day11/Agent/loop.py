from memory import save_memory, search_semantic_memory
from task_planner import decompose_task
from state import *

async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, client):

       # step 1, create initial step
       state = create_state(user_request)
       memories = search_semantic_memory(user_request)

       for memory in memories:
              add_memory(state, memory)
       print("State got created: ", state)

       # Break user request to small tasks
       tasks = decompose_task(user_request)
       print("tasks got created: ", tasks)

       # Add tasks in the state
       add_tasks(state, tasks)
       print("\n Task Plan")
       print("--------------")
       for item in state["tasks"]:
              print("-",item["task"])

       # While can_continue will make loop run until no of steps completed or all actions taken
       while can_continue(state):
              print(f"--------Step {state['current_step']+1}----------")

              print("state: ",state)

              if state['current_step'] >= len(state["tasks"]):
                     answer = format_answer(state)
                     save_memory(user_request, answer)
                     finish(state, answer)
                     break
              # ask the planner for the next decision
              decision = planner(state, tools)
              print("planner tool:", decision)

              if decision == "FINISH":
                     answer = format_answer(state)
                     save_memory(user_request, answer)
                     finish(state, answer)
                     break

              # Extract task and tool
              id, tool = parse_decision(decision)
              print("Id: ", id)
              print("Tool: ", tool)
              if tool == "FINISH":
                     answer = format_answer(state)
                     save_memory(user_request, answer)
                     finish(state, answer)
                     break

              if not id or not tool:
                     add_result(
                            state,
                            "Invalid planner decision"
                     )
                     next_step(state)
                     continue

              # We will execute the action
              observation = await execute_action(tool, state, client)

              # add action to state
              add_action(state, tool)

              # We will remeber the observation
              record_observation(state, tool, observation)

              # Save observation as intermediate result
              add_result(state, observation)

              # Mark task as complete
              if not observation.lower().startswith("error"):
                     complete_task(state, id)
              else:
                     add_result(state, "The previous action failed. The planner much reconsider")

              # We will move to next iteration
              next_step(state)

       # finally coming out of can_continue loop
       return state

def parse_decision(decision):
       id = None
       tool = None
       for line in decision.splitlines():
              line = line.strip()

              if line.startswith("ID:"):
                     id = line[3:].strip()
              elif line.startswith("TOOL:"):
                     tool = line[5:].strip()
       return id, tool