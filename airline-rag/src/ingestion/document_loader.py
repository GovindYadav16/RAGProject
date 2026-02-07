import os
from typing import List

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader
)
from langchain_core.documents import Document


def load_documents(data_dir: str) -> List[Document]:
    documents = []

    if not os.path.exists(data_dir):
        raise FileNotFoundError(f"Data directory not found: {data_dir}")

    for file_name in os.listdir(data_dir):
        file_path = os.path.join(data_dir, file_name)

        if file_name.lower().endswith(".txt"):
            loader = TextLoader(file_path, encoding="utf-8")
            documents.extend(loader.load())

        elif file_name.lower().endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())

    if not documents:
        raise ValueError("No documents loaded. Check data/raw directory.")

    print(f"Loaded {len(documents)} document pages")

    return documents
