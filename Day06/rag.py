
import os

from dotenv import load_dotenv
from openai import OpenAI

from embedding import get_embedding
from retriever import get_embedded_document, load_documents, retrieve


documents = load_documents()
embedded_document = get_embedded_document(documents)

load_dotenv()

client = OpenAI(
       base_url=os.getenv("BASE_URL"),
       api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("      My AI Assistant")
print("=" * 40)

prompt = """
Answer the question using only
the following information.

Context:

{}

Question:

{}
Don't invent answer on your own
"""

while True:
       user_input = input("\nYou : ")

       if user_input.lower() == "quit":
              print("Goodbye! Have a great day")
              break
       best_document = retrieve(embedded_document, user_input)
       print(f"Best document: {best_document}")
       context = documents[best_document]
       user_prompt = prompt.format(context, user_input)

       response = client.chat.completions.create(
              model = os.getenv("MODEL"),
              messages = [
                     {
                            "role": "user",
                            "content": user_prompt
                     }
              ]
       )

       print("\nAI: ", response.choices[0].message.content)

