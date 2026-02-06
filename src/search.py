import os
from dotenv import load_dotenv
from src.vectorstore import FAISSVectorStore
from langchain_groq import ChatGroq

load_dotenv()

class RAGSearch:
  def __init__(self, persist_dir: str="faiss_store",embedding_model: str="all-MiniLM-L6-v2",llm_model: str = "llama-3.3-70b-versatile"):
    self.vector_store = FAISSVectorStore(persist_dir,embedding_model)
    #load or build vector store
    faiss_path = os.path.join(persist_dir, "faiss.index")
    meta_path = os.path.join(persist_dir, "metadata.pkl")
    if not os.path.exists(faiss_path) or not os.path.exists(meta_path):
      from data_loader import load_all_documents
      docs = load_all_documents("data")
      self.vector_store.build_from_chunks(docs)
    else:
      self.vector_store.load()
    groq_api_key = os.getenv("GROQ_API_KEY")
    self.llm = ChatGroq(api_key=groq_api_key, model=llm_model)
    print(f"[INFO] Groq LLM initialized with model: {llm_model}")
  
  def search_and_summarize(self, query:str, top_k:int=5)-> str:
    results = self.vector_store.query(query, top_k)
    texts=[r["metadata"].get("text", "") for r in results if r["metadata"]]
    context = "\n\n".join(texts)
    if not context:
      return "No relevant information found in the documents."
    prompt = f"Summarixe the following Context for the query:\n{context}\n\nQuestion: {query}\nAnswer:"
    response = self.llm.invoke(prompt)
    return response.content