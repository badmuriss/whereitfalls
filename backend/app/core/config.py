from functools import lru_cache

from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "WhereItFalls"
    app_env: str = "local"
    database_url: str = "sqlite:///./whereitfalls.db"
    spacetrack_user: str | None = None
    spacetrack_pass: str | None = None
    celestrak_base: AnyHttpUrl = "https://celestrak.org"
    ingest_interval_hours: int = Field(default=6, ge=1, le=24)
    # Cache de fontes externas. Space-Track proíbe buscar o mesmo GP/ephemeris
    # mais de 1x/hora; TLE/TIP mudam devagar, então TTL alto é seguro.
    spacetrack_gp_cache_minutes: int = Field(default=720, ge=60, le=10080)
    spacetrack_tip_cache_minutes: int = Field(default=60, ge=0, le=1440)

    model_config = SettingsConfigDict(
        env_file=("../.env", ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
