import os
from functools import lru_cache

from pydantic import BaseModel


class Settings(BaseModel):
    app_env: str = "local"
    database_url: str = "postgresql+psycopg://career_ops:your_password_here@db:5432/career_ops"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            app_env=os.getenv("APP_ENV", cls.model_fields["app_env"].default),
            database_url=os.getenv(
                "DATABASE_URL",
                cls.model_fields["database_url"].default,
            ),
        )


@lru_cache
def get_settings() -> Settings:
    return Settings.from_env()
