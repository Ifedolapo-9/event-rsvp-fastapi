from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI RSVP"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str

    # Security
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    ALGORITHM: str = "H5256"
    SECRET_KEY: str

    class Config:
        env_file = ".env" 
        env_file_encoding = "utf-8"
        extra = "ignore" 

settings = Settings()



# Verification Check
if __name__ == "__main__":
    print(f"Project Name: {settings.PROJECT_NAME}")
    if settings.DATABASE_URL:
        print(f"Database URL loaded: {settings.DATABASE_URL[:15]}...")
    else:
        print("Database URL not found!")


# from pydantic_settings import BaseSettings

# class Settings(BaseSettings):
#     PROJECT_NAME: str = "FastAPI RSVP"
#     API_V1_STR: str = "/api/v1"

# #DB
# DATABASE_URL: str

# class Config:
#   env_file = ".env" 
#   env_file_encoding = "utf-8"

# settings = Settings()