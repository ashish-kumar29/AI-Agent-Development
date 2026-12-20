from urllib import response

from openai import OpenAI, base_url
from dotenv import load_dotenv
import os

client = OpenAI(
       base_url = os.getenv("GEMINI_BASE_URL"),
       api_key= os.getenv("GEMINI_API_KEY")
)

def generate_answer(query, results):
       context = "\n\n".join(
              result["text"]
              for result in results
       )

       prompt = f"""
Answer the user's question using only the provided context.
Context:
{context}

Question:
{query}

Rules:
1. Use only the provided context.
2. Do not invent information. Don't make answer on your own.
3. If the answer is not present, say that information is not available but don't invent answer.
4. Give clear and concise answer.
"""
       response = client.chat.completions.create(
              model=os.getenv("GEMINI_MODEL"),
              messages = [
                     {
                            "role": "user",
                            "content": prompt
                     }
              ]
       )
       return response.choices[0].message.content.strip()