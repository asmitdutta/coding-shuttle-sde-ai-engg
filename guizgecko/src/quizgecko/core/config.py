from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    openrouter_api_key: str
    openrouter_text_model: str | None = None
    openrouter_vision_model: str | None = None
    openrouter_audio_model: str | None = None
    openrouter_embedding_model: str | None = None
    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str | None = None


    model_config = SettingsConfigDict(
        env_file=".env",  # relative to the folder you run commands from
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()