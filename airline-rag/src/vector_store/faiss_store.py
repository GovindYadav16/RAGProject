from langchain.vectorstores import FAISS
from langchain.docstore.document import Document


class FAISSVectorStore:
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model
        self.db = None

    def build_index(self, texts: list[str]):
        documents = [Document(page_content=t) for t in texts]
        self.db = FAISS.from_documents(documents, self.embedding_model)

    def similarity_search(self, query: str, k: int = 4):
        return self.db.similarity_search(query, k=k)
