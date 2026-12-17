

def create_state(user_request, max_steps=5):
       return {
              "user_request": user_request,
              "tasks" : [],
              "results": [],
              "current_task": None,
              "current_step": 0,
              "max_steps": max_steps,
              "actions": [],
              "observations": [],
              "memories": [],
              "finished": False,
              "final_answer": ""
       }


def add_tasks(state, tasks):
       for task in tasks:
              state["tasks"].append({
                     "id": "T" + str(len(state["tasks"])),
                     "task": task,
                     "status": "pending"
              })

def complete_task(state, id):
       for item in state["tasks"]:
              if id == item["id"]:
                     item["status"] = "completed"
                     return

def add_action(state, action):
       state["actions"].append(action)

def record_observation(state, action, observation):
       state["observations"].append(
              {
                     "step": state["current_step"],
                     "action": action,
                     "observation": observation
              }
       )

def add_memory(state, memory):
       state["memories"].append(memory)


def add_result(state, result):
       state["results"].append(result)

def get_pending_tasks(state):
       # pending_tasks = []
       # for item in state["tasks"]:
       #        if item["status"] == "pending":
       #               pending_tasks.append(item)
       # return pending_tasks

       # another way
       return [
              item["task"] for item in state["tasks"] if item["status"] == "pending"
       ]

def all_task_completed(state):
       return all(
              item["status"] == "completed" for item in state["tasks"]
       )

def next_step(state):
       state["current_step"]+=1

def can_continue(state):
       return (
              not state["finished"] 
              and
              state["max_steps"] > state["current_step"]
       )

def finish(state, answer):
       state["final_answer"] = answer
       state["finished"]= True