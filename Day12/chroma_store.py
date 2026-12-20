import chromadb

client = chromadb.PersistentClient(
       path="./chroma_db"
)

collection = client.get_or_create_collection(
       name="documents"
)


def add_chunks(chunks):
       documents = []
       embeddings = []
       chunk_ids = []
       metadatas = []
       for chunk in chunks:
              documents.append(chunk["text"])
              embeddings.append(chunk["embedding"])
              chunk_ids.append(f'{chunk["source"]}_'
                               f'{chunk["chunk_id"]}')
              metadatas.append(
                     {
                            "source": chunk["source"],
                            "chunk_id": chunk["chunk_id"]
                     }
              )
       collection.upsert(
              ids=chunk_ids,
              documents=documents,
              embeddings=embeddings,
              metadatas=metadatas
       )

def chroma_search(query_embedding, top_k=5):
       # results =  collection.query(
       #        query_embeddings=[
       #               query_embedding
       #        ],
       #        n_results=top_k
       # )
       # lets say there are multiple source like python.txt, mcp.txt, rag.txt and we want chunk from python.txt only the nwe can use metadata filtering
       results = collection.query(
              query_embeddings=[query_embedding],
              n_results=top_k,
              where={
                     "source":"python.txt"
              }
       )
       return results