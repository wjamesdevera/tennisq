from functools import lru_cache
from typing import Literal

from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", hide_input_in_errors=True)

    app_name: str = "TennisQServer"
    app_env: Literal["local", "test", "production"]
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    debug: bool = False
    db_url: PostgresDsn = Field(repr=False)
    db_test_url: PostgresDsn = Field(repr=False)


@lru_cache
def get_settings() -> Settings:
    return Settings()
