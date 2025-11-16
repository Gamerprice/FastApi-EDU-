from pydantic_settings import BaseSettings
from pydantic import model_validator, Field, BaseModel, ConfigDict
from typing import Optional

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    DATABASE_URL: Optional[str] = None

    model_config = ConfigDict(env_file="/Users/vladislavkosovan/PycharmProjects/Backend[Edu]/.env")

    @model_validator(mode="after")
    def get_database_url(self):
        self.DATABASE_URL = (
            f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}/{self.DB_NAME}"
        )
        return self



settings = Settings()

print(settings.DATABASE_URL)
print(settings.DB_HOST, settings.DB_USER, settings.DB_NAME)

