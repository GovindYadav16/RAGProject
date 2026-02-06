from src.config.settings import config


def generate_llm_response(
    client,
    prompt: str,
    temperature: float = None,
    max_tokens: int = None
):
    response = client.chat.completions.create(
        model=config.llm.model_name,
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature if temperature is not None else config.llm.default_temperature,
        max_tokens=max_tokens if max_tokens is not None else config.llm.default_max_tokens
    )

    return response.choices[0].message.content.strip()


def generate_answer(prompt: str, client):
    return generate_llm_response(client, prompt)
