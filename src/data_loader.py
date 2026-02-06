from pathlib import Path
from typing import List, Any
from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader 

def load_all_documents(file_path: str) -> List[Any]:
  """Load documents from a file based on its extension.
  supported file types: .pdf, .txt, .csv, .docx, .xlsx, .json"""

  #use project root data folder
  data_folder = Path(file_path).resolve()
  print(f"[DEBUG] Data path:{data_folder}")
  documents =[]

  #pdf files
  pdf_files = list(data_folder.glob("**/*.pdf"))
  print(f"[DEBUG] Found {len(pdf_files)} PDF files. {[str(f) for f in pdf_files]}")
  for pdf_file in pdf_files:
    print(f"[DEBUG] Loading PDF file: {pdf_file}")
    try:
      loader = PyPDFLoader(str(pdf_file))
      loaded = loader.load()
      print(f"[DEBUG] Loaded {len(loaded)} documents from {pdf_file}")
      documents.extend(loaded)
    except Exception as e:
      print(f"[ERROR] Failed to load PDF file {pdf_file}: {e}")
  return documents  

  #text files
  text_files = list(data_folder.glob("**/*.txt"))
  print(f"[DEBUG] Found {len(text_files)} text files. {[str(f) for f in text_files]}")
  for text_file in text_files:
    print(f"[DEBUG] Loading text file: {text_file}")
    try:
      loader = TextLoader(str(text_file))
      loaded = loader.load()
      print(f"[DEBUG] Loaded {len(loaded)} documents from {text_file}")
      documents.extend(loaded)
    except Exception as e:
      print(f"[ERROR] Failed to load text file {text_file}: {e}")

  #csv files
  csv_files = list(data_folder.glob("**/*.csv"))
  print(f"[DEBUG] Found {len(csv_files)} CSV files. {[str(f) for f in csv_files]}")
  for csv_file in csv_files:
    print(f"[DEBUG] Loading CSV file: {csv_file}")
    try:
      loader = CSVLoader(str(csv_file))
      loaded = loader.load()
      print(f"[DEBUG] Loaded {len(loaded)} documents from {csv_file}")
      documents.extend(loaded)
    except Exception as e:
      print(f"[ERROR] Failed to load CSV file {csv_file}: {e}")

  #docx files
  #sql files
  #json files 