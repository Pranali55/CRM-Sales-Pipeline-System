from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CRM & Sales Pipeline System"
    database_url: str = "postgresql+psycopg://crm_user:change-this-password@localhost:5432/crm_db"
    secret_key: str = "development-only-change-me"
    access_token_expire_minutes: int = 60
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
