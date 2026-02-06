import json
from src.llm.client import get_llm_client
from src.experiments.prompt_parameter_runner import run_prompt_comparison


def main():
    client = get_llm_client()

    with open("data/evaluation_questions.json") as f:
        questions = json.load(f)

    for q in questions:
        print("=" * 80)
        print(f"QUESTION: {q}")
        print("=" * 80)

        results = run_prompt_comparison(q, client)

        for r in results:
            print(f"\nPrompt Version: {r['PromptVersion']}")
            print("Answer:")
            print(r["Answer"])
            print("Scores:")
            print(
                f"Relevance={r['Relevance']}, "
                f"Clarity={r['Clarity']}, "
                f"PolicyAlignment={r['PolicyAlignment']}, "
                f"Completeness={r['Completeness']}"
            )


if __name__ == "__main__":
    main()
