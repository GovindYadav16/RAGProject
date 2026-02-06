def base_prompt(question: str) -> str:
    return f"""
You are an airline HR policy assistant.

Answer the following employee question clearly and accurately.
If policy details are not available, say so explicitly.

Question:
{question}
"""


def strict_policy_prompt(question: str) -> str:
    return f"""
You are an airline HR policy assistant.

Follow these rules:
- Answer ONLY using official airline HR policy language
- Do not speculate
- Keep the answer concise and professional

Question:
{question}
"""


def detailed_explanatory_prompt(question: str) -> str:
    return f"""
You are an airline HR policy assistant.

Provide:
- A clear answer
- Any conditions or exceptions
- A short explanation in simple terms

Question:
{question}
"""


prompt_variants = {
    "Base Prompt": base_prompt,
    "Strict Policy Prompt": strict_policy_prompt,
    "Detailed Explanation Prompt": detailed_explanatory_prompt
}
