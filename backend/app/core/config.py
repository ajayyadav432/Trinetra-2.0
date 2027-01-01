from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional
import os

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    # App
    APP_NAME: str = "SIH26151 Threat Intelligence Workbench"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    # API
    API_V1_PREFIX: str = "/api/v1"

    # Database - PostgreSQL
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "sih26151"
    POSTGRES_PASSWORD: str = "sih26151"
    POSTGRES_DB: str = "sih26151"
    DATABASE_URL: Optional[str] = None

    # Database - Neo4j
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "sih26151"

    # Redis (for caching/queue)
    REDIS_URL: str = "redis://localhost:6379/0"

    # NATS
    NATS_URL: str = "nats://localhost:4222"

    # Security
    SECRET_KEY: str = "dev-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # ML Models
    SPACY_MODEL: str = "en_core_web_sm"
    SENTENCE_TRANSFORMER_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    MODEL_CACHE_DIR: str = str(PROJECT_ROOT / "models")

    # Ingestion
    INGESTION_BATCH_SIZE: int = 100
    INGESTION_INTERVAL_SECONDS: int = 300

    # Scoring
    SCORING_VERSION: str = "1.0"
    CONFIDENCE_THRESHOLD_LOW: float = 0.3
    CONFIDENCE_THRESHOLD_MEDIUM: float = 0.6
    CONFIDENCE_THRESHOLD_HIGH: float = 0.8

    # Demo mode
    DEMO_MODE: bool = True
    DEMO_DATA_PATH: str = str(PROJECT_ROOT / "demo_data")

    class Config:
        env_file = ".env"
        case_sensitive = True

    @property
    def database_url_sync(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    @property
    def database_url_async(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


settings = Settings()