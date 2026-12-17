import json
# Python can directly work with SQLite
import sqlite3
import numpy as np
from openai import OpenAI
import os
from dotenv import load_dotenv

from memory_extractor import extract_memory

load_dotenv()
DATABASE = "ashmemory.ashdb"

embedding_client = OpenAI(
       base_url= os.getenv("GEMINI_BASE_URL"),
       api_key= os.getenv("GEMINI_API_KEY")
)
def create_database():
       connection = sqlite3.connect(DATABASE)
       cursor = connection.cursor()
       cursor.execute("""
Create table if not exists memories (
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_message TEXT,
assistant_message TEXT,
embedding TEXT,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP )
""")
       connection.commit()
       connection.close()

def create_embedding(text):
       response = embedding_client.embeddings.create(
              model= os.getenv("GEMINI_EMBEDDING_MODEL"),
              input = text
       )
       return response.data[0].embedding

def cosine_similiarity(vector1, vector2):
       v1 = np.array(vector1)
       v2 = np.array(vector2)

       return np.dot(v1, v2)/(
              np.linalg.norm(v1)*
              np.linalg.norm(v2)
       )

def save_memory(user_message, assistant_message):
       fact = extract_memory(user_message, assistant_message)
       if fact != "NONE":
              save_semantic_memory(fact)




def save_semantic_memory(fact):
       print("Creating embedding")
       embedding = create_embedding(fact)
       print("Connecting to DB")
       connection = sqlite3.connect(DATABASE)
       cursor = connection.cursor()
       cursor.execute("""
INSERT INTO memories (user_message, assistant_message, embedding)
VALUES (?,?,?)
""",
              (
                     fact,"", json.dumps(embedding)
              )
       )
       connection.commit()
       connection.close()
       print("Task completed")

def search_semantic_memory(query, top_k=3, threshold=0.6):
       print("Search started")
       query_embedding = create_embedding(query)
       print("Embedding got created")
       connection = sqlite3.connect(DATABASE)
       cursor = connection.cursor()
       cursor.execute(
              """
SELECT user_message, assistant_message, embedding, created_at
FROM memories
"""
       )
       rows = cursor.fetchall()
       connection.close()
       print("Result fetched")

       results = []
       for (user_message, assistant_message, embedding_json, created_at) in rows:
              memory_embedding = json.loads(embedding_json)
              score = cosine_similiarity(query_embedding, memory_embedding)
              if score >= threshold:
                     results.append({
                            "user_messgage": user_message,
                            "assistant_message": assistant_message,
                            "created_at": created_at,
                            "score": score
                     })
       results.sort(
              key = lambda item: item["score"],
              reverse = True
       )
       return results[:top_k]
       