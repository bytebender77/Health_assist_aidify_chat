"""
Configuration settings for Health Assistant Bot
"""
import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    FLASK_ENV: str = Field(default="development")
    SECRET_KEY: str = Field(default="change-me-in-production")
    DEBUG: bool = Field(default=False)
    PORT: int = Field(default=5001)  # Default to 5001 to avoid macOS AirPlay conflict
    
    # Twilio
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_WHATSAPP_NUMBER: str
    WEBHOOK_URL: Optional[str] = None
    
    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = Field(default="gpt-4o-mini")
    OPENAI_MAX_TOKENS: int = Field(default=500)
    OPENAI_TEMPERATURE: float = Field(default=0.3)
    
    # Google Gemini
    GOOGLE_API_KEY: str
    GEMINI_MODEL: str = Field(default="gemini-2.0-flash-exp")
    GEMINI_MAX_TOKENS: int = Field(default=500)
    GEMINI_TEMPERATURE: float = Field(default=0.3)
    
    # Database
    DATABASE_URL: str = Field(default="sqlite:///./health_assistant.db")
    REDIS_URL: str = Field(default="redis://localhost:6379/0")
    
    # Vector Database
    CHROMA_PERSIST_DIR: str = Field(default="./data/chroma_db")
    EMBEDDING_MODEL: str = Field(default="all-MiniLM-L6-v2")
    
    # Features
    ENABLE_TRANSLATION: bool = Field(default=True)
    ENABLE_VOICE_SUPPORT: bool = Field(default=False)
    CACHE_TTL: int = Field(default=3600)
    MAX_CONVERSATION_HISTORY: int = Field(default=10)
    
    # Safety
    EMERGENCY_KEYWORDS: list = Field(default=[
        "chest pain", "can't breathe", "suicide", "overdose", 
        "severe bleeding", "unconscious", "heart attack", "stroke"
    ])
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO")
    SENTRY_DSN: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()