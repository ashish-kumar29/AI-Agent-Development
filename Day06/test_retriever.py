

from embedding import get_embedding
from retriever import get_embedded_document, load_documents, retrieve

documents = load_documents()
embedded_document = get_embedded_document(documents) 
while(True):
       input1 = input("enter text: ")
       if(input1 == "exit"):
              break
       print(input1)
       fileName = retrieve(embedded_document, input1)
       print(fileName)