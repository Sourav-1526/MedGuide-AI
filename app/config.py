
import os
import certifi

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# SSL certificate fix
ssl_cert = os.environ.get("SSL_CERT_FILE")

if not ssl_cert or not os.path.exists(ssl_cert):
    os.environ["SSL_CERT_FILE"] = certifi.where()

load_dotenv()


class Settings(BaseSettings):

    # API Keys
    groq_api_key: str = ""
    pinecone_api_key: str = ""
    tavily_api_key: str = ""

    # Pinecone
    pinecone_index: str = "medical-agent-demo"

    # Groq models
    groq_chat_model: str = "openai/gpt-oss-120b"
    groq_vision_model: str = ""

    # HuggingFace embeddings (local)
    groq_embed_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    # Application settings
    api_token: str = ""
    allowed_origins: str = (
        "http://localhost:8000,"
        "http://127.0.0.1:8000"
    )

    def __init__(self, **values):
        super().__init__(**values)
        self.pinecone_api_key = self.pinecone_api_key.strip()
        self.groq_api_key = self.groq_api_key.strip()
        self.tavily_api_key = self.tavily_api_key.strip()

        
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
