import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    env_origin = os.getenv("ORIGINS")

settings = Settings()