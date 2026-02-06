# RAG Project

## Description

This is a Retrieval-Augmented Generation (RAG) project built using Python. It leverages LangChain, FAISS, and other libraries to load documents (PDFs, text files, etc.), generate embeddings, store them in a vector database, and perform search and summarization queries.

## Features

- **Document Loading**: Supports loading documents from various formats including PDF, TXT, CSV, DOCX, XLSX, and JSON.
- **Embedding Generation**: Uses Sentence Transformers to create embeddings for document chunks.
- **Vector Storage**: Utilizes FAISS for efficient vector storage and retrieval.
- **Search and Summarization**: Implements RAG search functionality to query documents and generate summaries.
- **Modular Architecture**: Organized into modules for data loading, embedding, vector storage, and search.

## Installation

### Prerequisites

- Python 3.14 or higher
- Virtual environment tool (e.g., venv, conda)

### Setting Up a VM Environment

1. **Using Docker (Recommended for VM Setup)**:
   - Ensure Docker is installed on your system.
   - Create a Dockerfile in the project root:

     ```
     FROM python:3.14-slim

     WORKDIR /app

     COPY requirements.txt .
     RUN pip install --no-cache-dir -r requirements.txt

     COPY . .

     CMD ["python", "app.py"]
     ```

   - Build and run the Docker container:
     ```
     docker build -t rag-project .
     docker run -it rag-project
     ```

2. **Manual VM Setup**:
   - Provision a VM with Python 3.14+ installed (e.g., on AWS, GCP, or local VirtualBox).
   - SSH into the VM and clone the repository:
     ```
     git clone <repository-url>
     cd rag
     ```

### Installing Dependencies

1. Create a virtual environment:

   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install all requirements from `requirements.txt`:

   ```
   pip install -r requirements.txt
   ```

   The requirements include:
   - langchain
   - langchain-community
   - langchain-core
   - pypdf
   - pymupdf
   - sentence-transformers
   - faiss-cpu
   - chromadb>=0.4.22
   - pydantic>=2.7.0
   - pydantic-settings>=2.0.0
   - numpy
   - typing-extensions
   - langchain-groq
   - python-dotenv

   Alternatively, if using `pyproject.toml`, install with:

   ```
   pip install -e .
   ```

## Usage

1. Ensure data files are placed in the `data/` directory (e.g., PDFs in `data/pdfs/`, text files in `data/text_files/`).
2. Run the main application:

   ```
   python app.py
   ```

   This will load the vector store and perform a sample query.

3. For interactive exploration, use the Jupyter notebooks in the `notebook/` directory:
   - `notebook/document.ipynb`: Examples of document loading and processing.
   - `notebook/pdf_loader.ipynb`: Specific to PDF loading.

## Project Structure

- `app.py`: Main entry point for the application.
- `src/`: Source code modules.
  - `data_loader.py`: Handles loading documents from various formats.
  - `embedding.py`: Manages embedding generation and chunking.
  - `vectorstore.py`: FAISS vector store implementation.
  - `search.py`: RAG search and summarization logic.
- `data/`: Directory for input documents.
- `faiss_store/`: Directory for FAISS index and metadata.
- `notebook/`: Jupyter notebooks for examples and testing.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and test thoroughly.
4. Submit a pull request.

## License

This project is licensed under the MIT License.
