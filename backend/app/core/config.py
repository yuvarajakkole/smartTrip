from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    openai_model: str = "gpt-4o"
    chroma_host: str = "chromadb"
    chroma_port: int = 8001
    chroma_collection: str = "travel_docs"
    max_context_turns: int = 10

    class Config:
        env_file = ".env"

settings = Settings()
