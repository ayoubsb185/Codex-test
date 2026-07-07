from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./market_intel.db"
    openai_api_key: str | None = None
    serpapi_api_key: str | None = None
    google_api_key: str | None = None
    google_cse_id: str | None = None
    frontend_origin: str = "http://localhost:3000"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
