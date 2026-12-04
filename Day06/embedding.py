import os

from dotenv import load_dotenv
from openai import OpenAI

from similiarity import cosine_similiarity

load_dotenv()
client = OpenAI(
       base_url=os.getenv("BASE_URL"),
       api_key=os.getenv("API_KEY")
)
def get_embedding(input):
       response = client.embeddings.create(
              model=os.getenv("EMBEDDING_MODEL"),
              input = input
       )
       embedding = response.data[0].embedding
       return embedding


