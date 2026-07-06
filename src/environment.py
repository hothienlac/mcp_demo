from pydantic_settings import BaseSettings, SettingsConfigDict


class Environment(BaseSettings):
    username: str
    password: str
    jwt_secret: str
    jwt_expiration_minutes: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


environment = Environment()
