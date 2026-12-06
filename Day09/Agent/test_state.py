from state import *

state = create_state("Generate a password and tell current time", 5)
print("Intial State")
print(state)

add_action(state, "generate_password")
print("state after adding action:\n", state)

record_observation(state, 
                   "generate_password",
                   "Password: Xiwoer905@k")
print("State after adding observation:\n", state)

next_step(state)
print("Increased current step\n", state)

print(can_continue(state))

finish(state, "Password: Xiwoer905@k")
print("state after getting final answer", state)
