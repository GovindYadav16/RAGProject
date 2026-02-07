from typing import List
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_documents(
    documents: List[Document],
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> List[Document]:
    """
    Split documents into smaller chunks while preserving metadata
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks: List[Document] = []

    for doc in documents:
        texts = splitter.split_text(doc.page_content)

        for text in texts:
            chunks.append(
                Document(
                    page_content=text,
                    metadata=doc.metadata
                )
            )

    print(f"Chunked into {len(chunks)} chunks")
    return chunks
