from src.llm.generator import generate_answer
from src.prompts.prompt_variants import base_prompt


class RAGPipeline:
    def __init__(self, retriever, client):
        self.retriever = retriever
        self.client = client

    def answer(self, question: str):
        docs = self.retriever.retrieve(question)
        context = "\n".join([d.page_content for d in docs])

        prompt = f"""
Use the following airline HR policy context to answer the question.

Context:
{context}

Question:
{question}
"""

        return generate_answer(prompt, self.client)
