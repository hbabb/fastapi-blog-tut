from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# src/core/config.py -> repository root, where .env lives.
REPO_ROOT = Path(__file__).resolve().parents[2]
BASE_DIR = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
DB_PATH = REPO_ROOT / "data" / "blog.db"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        env_file=REPO_ROOT / ".env",
        env_file_encoding="utf-8",
    )

    app_env: str

    database_url: str = "sqlite:///" + str(DB_PATH)
    api_host: str = "127.0.0.1"
    api_port: int = 8000
    log_level: str = "INFO"
    log_json: bool = True

    secret_key: SecretStr
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # S3 Configuration
    # s3_bucket_name: str
    # s3_region: str = "us-east-1"
    # s3_access_key_id: SecretStr | None = None
    # s3_secret_access_key: SecretStr | None = None
    # s3_endpoint_url: str | None = None
    #
    # max_upload_size_bytes: int = 5 * 1024 * 1024
    #
    # posts_per_page: int = 10
    #
    # reset_token_expire_minutes: int = 60
    #
    # mail_server: str = "localhost"
    # mail_port: int = 587
    # mail_username: str = ""
    # mail_password: SecretStr = SecretStr("")
    # mail_from: str = "noreply@example.com"
    # mail_use_tls: bool = True
    #
    # frontend_url: str = "http://localhost:8000"


settings = Settings()  # type: ignore[call-arg] # Loaded from .env file
