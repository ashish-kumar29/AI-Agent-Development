from validate_task import validate_task
from agent.manager import run_manager
from logger import logger 
def main():
       print("="*50)
       print("MULTI-AGENT AI SYSTEM")
       logger.info("MULTI-AGENT AI SYSTEM")
       print("="*50)
       try:
              task = input("\nENter your task")
              task = validate_task(task)
              result_state = run_manager(task)
              print("\n"+"="*50)
              print("RESEARCH")
              print("="*50)
              print(result_state["research"])


              print("\n"+"="*50)
              print("CODE")
              print("="*50)
              print(result_state["code"])
              
              print("\n"+"="*50)
              print("REVIEW")
              print("="*50)
              print(result_state["review"])
       except Exception as e:
              print("Error:", e)

if __name__=="__main__":
       main()