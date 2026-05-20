import os
from pathlib import Path
from dotenv import load_dotenv

# Загружаем .env из корня проекта
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_BASE_URL = "https://api.proxyapi.ru/openai/v1"
    
    EMBEDDING_MODEL = "text-embedding-3-small"
    GENERATION_MODEL = "gpt-4o-mini"

    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
    
    DOWNLOADS_DIR = BASE_DIR / "downloads"

settings = Settings()