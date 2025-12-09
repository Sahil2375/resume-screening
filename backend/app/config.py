from pydantic import BaseSettings



class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24
    OPENAI_API_KEY: str
    SPACY_MODEL: str = "en_core_web_sm"

    class Config:
        env_file = ".env"


settings = Settings()