from pydantic_settings import BaseSettings
from functools import lru_cache
class Settings(BaseSettings):
DATABASE_URL: str = "postgresql://mei_user:mei_pass@db:5432/mei_db"
SECRET_KEY: str = "sua-chave-secreta-muito-segura-aqui"
ALGORITHM: str = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
plain
Copy
class Config:
    env_file = ".env"
@lru_cache()
def get_settings():
return Settings()