import os

class Settings:
    # Database
    DATABASE_URL: str = "sqlite:///./student_management.db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    CACHE_EXPIRE_SECONDS: int = 60  # الكاش يتبدل كل دقيقة
    
    # JWT
    SECRET_KEY: str = "your-super-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # App
    APP_NAME: str = "Student Management System"
    DEBUG: bool = True

settings = Settings()

