from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    GEMINI_API_KEY: str = Field(..., env="GEMINI_API_KEY")
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Trade Opportunities API"
    
    class Config:
        env_file = ".env"

settings = Settings()
