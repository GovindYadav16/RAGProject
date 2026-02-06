from src.prompts.prompt_variants import prompt_variants
from src.llm.generator import generate_answer
from src.evaluation.llm_evaluator import evaluate_answer_with_llm


def run_prompt_comparison(question: str, client):
    results = []

    for prompt_name, prompt_builder in prompt_variants.items():
        prompt = prompt_builder(question)

        answer = generate_answer(prompt, client)
        evaluation = evaluate_answer_with_llm(question, answer, client)

        results.append({
            "PromptVersion": prompt_name,
            "Answer": answer,
            "Relevance": evaluation.get("Relevance"),
            "Clarity": evaluation.get("Clarity"),
            "PolicyAlignment": evaluation.get("PolicyAlignment"),
            "Completeness": evaluation.get("Completeness"),
        })

    return results


def run_temperature_experiments(question: str, client, temperatures):
    results = []

    for temp in temperatures:
        prompt = list(prompt_variants.values())[0](question)

        answer = generate_answer(
            prompt=prompt,
            client=client
        )

        evaluation = evaluate_answer_with_llm(question, answer, client)

        results.append({
            "Temperature": temp,
            "Answer": answer,
            "Relevance": evaluation.get("Relevance"),
            "Clarity": evaluation.get("Clarity"),
            "PolicyAlignment": evaluation.get("PolicyAlignment"),
            "Completeness": evaluation.get("Completeness"),
        })

    return results
