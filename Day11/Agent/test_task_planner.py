

from task_planner import decompose_task


user_request = input("User:\n")
tools = decompose_task(user_request)
for tool in tools:
       print(tool)