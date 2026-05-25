from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):

    DATABASE_URL: str

    OPENAI_API_KEY: str = ""

    GROQ_API_KEY: str = ""

    LLM_PROVIDER: str

    MODEL_NAME: str

    class Config:
        env_file = ".env"


@lru_cache
def get_settings():

    return Settings()


settings = get_settings()