from workers.research_agent import research
from workers.coding_agent import write_code
from workers.reviewer_agent import review_code
from agent.state import create_state
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
MAX_REVISION=3

client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)

def choose_worker(state):
       prompt=f"""
You are a manager agent. Your job is to decide which worker should be called NEXT.
Original task:
{state["task"]}
Research:
{state["research"]}
Code:
{state["code"]}
Review:
{state["review"]}
History:
{state["history"]}
Revision Count:
{state["revision_count"]}
Maximum Revision:
{MAX_REVISION}

Avaialable workers:
research
coding
review

Rules:
1. Choose research if research is needed and has not been completed.
2. Choose coding when research is available but code is not available.
3. If review.status is "need_revision", choose coding so that code can be revised.
4. Choose review when code is avaiable but review is not available.
5. If the previous review requested revision and new code has been generated, then choose review again.
6. If the latest review status is "approved", then choose finish.
7. If the maximum revision count has been reached then choose finish.

Return only one of these words:
research
coding
review
finish
"""
       response = client.chat.completions.create(
              model= os.getenv("GEMINI_MODEL"),
              messages=[
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )
       return response.choices[0].message.content.strip().lower()


def run_manager(task):
       state = create_state(task)
       while True:
              worker_task = choose_worker(state)
              print(f"\nManager Selected: {worker_task}")
              if worker_task == "research":
                     state["research"]=research(state["task"])
                     state["history"].append("research")
              elif worker_task == "coding":
                     feedback=""
                     if state["review"] and state["revision_count"]>=MAX_REVISION:
                            print("\nMaximum revision reached")
                            break

                     if state["review"]:
                            feedback = state["review"].get("feedback","")
                            state["revision_count"]+=1
                     state["code"]=write_code(state["task"], state["research"], feedback)
                     state["history"].append("coding")
              elif worker_task == "review":
                     state["review"]=review_code(state["task"], state["code"])
                     state["history"].append("review")
              elif worker_task=="finish":
                     break
              else:
                     raise ValueError(f"Unknown worker: {worker_task}")
       # return {
       #        "research":state["research"],
       #        "code": state["code"],
       #        "review": state["review"]
       # }
       return state