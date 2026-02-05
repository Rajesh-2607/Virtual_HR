"""
Configuration settings for the HR AI Voice Assistant.
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application configuration settings."""
    
    # Application Settings
    APP_NAME: str = "AI Voice Assistant - Virtual HR Interview System"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # OpenAI Settings (Optional - for advanced NLP)
    OPENAI_API_KEY: Optional[str] = None
    
    # Interview Settings
    MAX_QUESTIONS_PER_SESSION: int = 10
    MIN_QUESTIONS_PER_SESSION: int = 5
    DEFAULT_DIFFICULTY: str = "intermediate"
    
    # Speech Settings
    SPEECH_RATE: int = 150
    SPEECH_VOLUME: float = 1.0
    
    # Evaluation Settings
    PASSING_SCORE: float = 60.0
    EXCELLENT_SCORE: float = 85.0
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
