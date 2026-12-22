from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "NOVA AI Enterprise"
    environment: str = "development"
    database_url: str = "sqlite:///./data/nova_memory.sqlite3"
    llm_base_url: str = ""
    llm_api_key: str = ""
    llm_model: str = ""
    allowed_tools: str = "memory_search,calculator"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def tool_allowlist(self) -> set[str]:
        return {item.strip() for item in self.allowed_tools.split(",") if item.strip()}

settings = Settings()
