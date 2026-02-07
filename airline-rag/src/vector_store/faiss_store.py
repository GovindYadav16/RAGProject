from langchain_community.vectorstores import FAISS
import os


class FAISSVectorStore:
    def __init__(self, embedding_model, index_path="data/faiss_index"):
        self.embedding_model = embedding_model
        self.index_path = index_path
        self.store = None  # this will hold the actual FAISS instance

    def build(self, documents):
        """
        Build FAISS index from documents and store it
        """
        self.store = FAISS.from_documents(
            documents,
            self.embedding_model
        )
        os.makedirs(self.index_path, exist_ok=True)
        self.store.save_local(self.index_path)
        return self.store

    def load(self):
        """
        Load FAISS index from disk
        """
        self.store = FAISS.load_local(
            self.index_path,
            self.embedding_model,
            allow_dangerous_deserialization=True
        )
        return self.store

    def similarity_search(self, query, k=4):
        """
        Proxy similarity search to FAISS
        """
        if self.store is None:
            raise ValueError("FAISS index not initialized. Call build() or load() first.")

        return self.store.similarity_search(query, k=k)
