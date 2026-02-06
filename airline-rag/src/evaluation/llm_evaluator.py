import json
from src.llm.generator import generate_llm_response


def evaluate_answer_with_llm(question: str, answer: str, client) -> dict:
    from src.prompts.evaluation_prompt import build_evaluation_prompt

    eval_prompt = build_evaluation_prompt(question, answer)

    raw_response = generate_llm_response(
        client=client,
        prompt=eval_prompt,
        temperature=0.0,
        max_tokens=200
    )

    try:
        return json.loads(raw_response)
    except json.JSONDecodeError:
        return {
            "Relevance": None,
            "Clarity": None,
            "PolicyAlignment": None,
            "Completeness": None,
            "error": "Invalid JSON from evaluator LLM"
        }
