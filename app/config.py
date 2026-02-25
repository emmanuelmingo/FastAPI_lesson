from pydantic_settings import BaseSettings

class Settings(BaseSettings): # its a models to ensure all our env variables are in the correct type
    DATABASE_URL : str
    SECRET_KEY : str
    ALGORITHM : str
    ACCESS_TOKEN_EXPIRE_MINUTES : int

    class Config:
        env_file = ".env"

settings = Settings()
