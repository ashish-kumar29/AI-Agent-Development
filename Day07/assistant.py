import os
from pyexpat.errors import messages
from dotenv import load_dotenv
from openai import OpenAI
from planner import choose_tool
from tools import generate_password, roll_dice, get_current_time
load_dotenv()

client = OpenAI(
       base_url=os.getenv("BASE_URL"),
       api_key=os.getenv("API_KEY")
)
print("="*40)
print(" My AI Assistant")
print("="*40)

while True:
       user_input = input("\nYou:")
       if user_input.lower()=="quit":
              print("\nAI: Goodbue! Have a good day")
              break
       tool = choose_tool(user_input)
       print(tool)
       if tool == "get_current_time":
              result = get_current_time()
       elif tool == "roll_dice":
              result = roll_dice()
       elif tool == "generate_password":
              result = generate_password()
       else:
              result = None
       print(result)
       prompt = f"""
       The user asked: {user_input}
       The tool returned: {result}
       Answr the user naturally. Don't add anything from your side in the answer. 
       If result is None, then answer it from llm model
       """
       response = client.chat.completions.create(  
              model = os.getenv("MODEL"),
              messages = [
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )
       print("\nAI: ", response.choices[0].message.content)

       
