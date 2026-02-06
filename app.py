from src.data_loader import load_all_documents
from src.embedding import EmbeddingManager
from src.vectorstore import FAISSVectorStore
from src.search import RAGSearch

#Example usage

if __name__ == "__main__":
  # docs = load_all_documents("data")
  store = FAISSVectorStore("faiss_store")
  # store.build_from_chunks(docs)
  store.load()
  # print(store.query("What is the description of Online School Textbook Reselling Platform?", top_k=3))

  rag_search = RAGSearch()
  query = "What is the description of Online School Textbook Reselling Platform?"
  summary = rag_search.search_and_summarize(query,top_k=3)
  print("Summary: ", summary)