from openai import OpenAI
from src.config.settings import config


def get_llm_client():
    if not config.api_key:
        raise ValueError("DEEPSEEK_API_KEY is not set")

    return OpenAI(
        api_key=config.api_key,
        base_url=config.llm.api_base
    )
