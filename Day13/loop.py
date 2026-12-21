from state import *

async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, tool_registery):

       # step 1, create initial step
       state = create_state(user_request, 5)
       print("State created")
       # While can_continue will make loop run until no of steps completed or all actions taken
       while can_continue(state):
              action = planner(state, tools)
              print("planner Selected:", action)
              if action["tool"] == "FINISH":
                     answer = format_answer(state)
                     finish(state, answer)
                     break

              # We will execute the action
              observation = await execute_action(action, state, tool_registery)

              # add action to state
              add_action(state, action)

              # We will remeber the observation
              record_observation(state, action, observation)

              # We will move to next iteration
              next_step(state)

       # finally coming out of can_continue loop
       return state

