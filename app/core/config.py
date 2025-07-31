from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()  # Loads variables from .env

class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+pymysql://root:81022sam@127.0.0.1:3306/farm_management"
    SECRET_KEY: str = "supersecretkey"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"  # Specifies where to load env variables from

settings = Settings()
