

from pathlib import Path
from pydoc import doc

from similiarity import cosine_similiarity
from embedding import get_embedding


def load_documents():
       documents={}
       folder = Path(__file__).parent/"knowledge"
       for file in folder.glob("*.txt"):
              documents[file.name] = file.read_text(encoding="utf-8")
       return documents

def get_embedded_document(documents):
       doc = documents.copy()
       for fileName, content in doc.items():
              content = get_embedding(content)
              doc[fileName] = content
       return doc

def retrieve(documents_embedding, question):
       req_fileName = None
       max_similiarity_val = 0 
       question_embedding = get_embedding(question)
       for fileName, embd_content in documents_embedding.items():
              cos_sim_val = cosine_similiarity(embd_content, question_embedding)
              if cos_sim_val > max_similiarity_val:
                     max_similiarity_val = cos_sim_val
                     req_fileName = fileName
       return req_fileName