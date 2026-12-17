from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL
ENV_FILE = Path(__file__).resolve().parent / ".env"


class Settings(BaseSettings):
    database_hostname: str
    database_port: int = 5432
    database_name: str
    database_username: str
    database_password: str
    database_sslmode: str = "prefer"
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.database_username,
            password=self.database_password,
            host=self.database_hostname,
            port=self.database_port,
            database=self.database_name,
            query={"sslmode": self.database_sslmode},
        )


settings = Settings()
