import json
from src.llm.client import get_llm_client
from src.prompts.prompt_variants import prompt_variants
from src.evaluation.llm_evaluator import evaluate_answer_with_llm

from src.ingestion.document_loader import load_documents
from src.chunking.text_chunker import chunk_documents
from src.embeddings.embedding_model import get_embedding_model
from src.vector_store.faiss_store import FAISSVectorStore
from src.rag.retriever import Retriever
from src.rag.pipeline import RAGPipeline


def main():
    # 1. LLM client
    client = get_llm_client()

    # 2. Load + chunk documents (from your Colab logic)
    raw_docs = load_documents("data/raw")
    chunks = chunk_documents(raw_docs)

    # 3. Embeddings + FAISS
    embedding_model = get_embedding_model()
    vector_store = FAISSVectorStore(embedding_model)
    vector_store.build(chunks)

    # 4. Retriever + RAG pipeline
    retriever = Retriever(vector_store)
    rag_pipeline = RAGPipeline(retriever, client)

    # 5. Questions
    with open("data/evaluation_questions.json") as f:
        questions = json.load(f)

    # 6. Prompt + RAG + Evaluation
    for question in questions:
        print("=" * 80)
        print(f"QUESTION: {question}")
        print("=" * 80)

        for name, prompt_builder in prompt_variants.items():
            answer = rag_pipeline.answer(question, prompt_builder)
            evaluation = evaluate_answer_with_llm(question, answer, client)

            print(f"\nPrompt: {name}")
            print("Answer:")
            print(answer)
            print("Scores:", evaluation)


if __name__ == "__main__":
    main()
