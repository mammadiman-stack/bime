from typing import Any, Dict, List, Optional, Union
import os
from dotenv import load_dotenv

dotenv_path = os.path.join(os.path.dirname(__file__), '../../.env')
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path, override=True)

class Settings:

    """Application settings"""
    API_V1_STR: str = os.getenv("API_V1_STR", "/api/v1")
    WEB:str = ""

    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    def __init__(self):
        cors_origins = os.getenv("BACKEND_CORS_ORIGINS", "*")
        if cors_origins != "*":
            if cors_origins.startswith("[") and cors_origins.endswith("]"):
                import json
                self.BACKEND_CORS_ORIGINS = json.loads(cors_origins)
            else:
                self.BACKEND_CORS_ORIGINS = [i.strip() for i in cors_origins.split(",")]

    POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "app")
    SQLALCHEMY_ECHO: bool = bool(os.getenv("SQLALCHEMY_ECHO",True))
    SQLALCHEMY_POOL_SIZE: int = int(os.getenv("SQLALCHEMY_POOL_SIZE",10))
    SQLALCHEMY_MAX_OVERFLOW: int = int(os.getenv("SQLALCHEMY_MAX_OVERFLOW",20))
    SQLALCHEMY_POOL_TIMEOUT: int = int(os.getenv("SQLALCHEMY_POOL_TIMEOUT",30))
    SQLALCHEMY_POOL_RECYCLE: int = int(os.getenv("SQLALCHEMY_POOL_RECYCLE",1800))
    
    
    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        """Construct database URI from components using standard psycopg2"""
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}/{self.POSTGRES_DB}"

settings = Settings()