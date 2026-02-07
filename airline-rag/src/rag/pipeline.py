from src.llm.generator import generate_answer


class RAGPipeline:
    def __init__(self, retriever, client):
        self.retriever = retriever
        self.client = client

    def answer(self, question: str, prompt_builder):
        docs = self.retriever.retrieve(question)

        context = "\n\n".join(
            [f"- {doc.page_content}" for doc in docs]
        )

        prompt = f"""
You are an airline HR policy assistant.
Answer the question ONLY using the context below.
If the answer is not present, say "Information not found in policy documents."

Context:
{context}

Question:
{question}
"""

        return generate_answer(prompt, self.client)
