import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from .env at project root
load_dotenv()


@dataclass
class LLMConfig:
    provider: str = "deepseek"
    model_name: str = "deepseek-chat"  # or deepseek-reasoner
    api_base: str = "https://api.deepseek.com"
    default_temperature: float = 0.2
    default_max_tokens: int = 512


@dataclass
class DataConfig:
    raw_dir: str = os.getenv("DATA_RAW_DIR", "./data/raw")


@dataclass
class AppConfig:
    api_key: str = os.getenv("DEEPSEEK_API_KEY")
    llm: LLMConfig = LLMConfig()
    data: DataConfig = DataConfig()


config = AppConfig()
