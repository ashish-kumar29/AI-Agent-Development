import os
from urllib import response
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(
       base_url=os.getenv("GEMINI_BASE_URL"),
       api_key=os.getenv("GEMINI_API_KEY")
)
def rerank(query, candidates, top_k=3):
       scored=[]
       for candidate in candidates:
              prompt= f"""
You are a document relevence evaluator.
User Query:
{query}
document:
candidate["text"]
Give a relevence score from 0 to 100/
100 = directly answer the query
0 = completely irrelevent
Return ONLY the number.
"""
              response = client.chat.completions.create(
                     model=os.getenv("GEMINI_MODEL"),
                     messages=[
                            {
                                   "role": "user",
                                   "content": prompt
                            }
                     ],
                     temperature=0
              )
              score_text = response.choices[0].message.content.strip()
              try:
                     score = float(score_text)
              except ValueError:
                     score=0   
              scored.append({
                     **candidate,
                     "rerank_score": score
              })

       scored.sort(
              key=lambda item:
              item["rerank_score"],
              reverse=True
       )
       return scored[:top_k]