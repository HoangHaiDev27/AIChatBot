from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os

class Settings(BaseSettings):
    # --- OpenAI Config ---
    OPENAI_API_KEY: str

    # --- Database Config ---
    # Khi chạy Docker, 'db' là tên service của Postgres
    DATABASE_URL: str = "postgresql://postgres:pass@db:5432/postgres"

    # --- Vector DB Config ---
    # 'vector-db' là tên service của Qdrant trong docker-compose
    VECTOR_DB_URL: str = "http://vector-db:6333"
    COLLECTION_NAME: str = "enterprise_knowledge"

    # --- Langfuse Config ---
    LANGFUSE_PUBLIC_KEY: str
    LANGFUSE_SECRET_KEY: str
    LANGFUSE_HOST: str = "http://langfuse:3000"

    # Cấu hình để Pydantic đọc file .env
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore" # Bỏ qua các biến thừa trong .env
    )

# Khởi tạo instance để dùng xuyên suốt dự án
settings = Settings()