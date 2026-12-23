from math import log

from llm import call_llm
from logger import logger

messages = [
       {
              "role": "user",
              "content": (
                     "Explain in 1 sentence"
                     "What an AI Agent is"
              )
       }
]
try:
       logger.info("Agent Started")
       result = call_llm(messages)
       logger.info("Agent finished")
       print("\nAI Agent result:")
       print(result)
except RuntimeError as e:
       logger.error("LLM request failed")
       print("Agent could not contact the llm.")
       print("reason:",e)