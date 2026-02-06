def build_evaluation_prompt(question: str, answer: str) -> str:
    return f"""
You are an expert evaluator for airline HR policy responses.

Evaluate the answer based on the following criteria.
Give a score from 1 (poor) to 5 (excellent) for each.

Criteria:
1. Relevance – Does the answer address the question?
2. Clarity – Is the answer easy to understand?
3. Policy Alignment – Is the answer consistent with HR policy tone?
4. Completeness – Are important details covered?

Question:
{question}

Answer:
{answer}

Respond ONLY in this JSON format:
{{
  "Relevance": <score>,
  "Clarity": <score>,
  "PolicyAlignment": <score>,
  "Completeness": <score>
}}
"""
