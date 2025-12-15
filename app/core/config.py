from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "College Resource & Clash Resolution Engine"
    DEBUG: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
