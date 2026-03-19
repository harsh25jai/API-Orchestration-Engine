import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    ENV = os.getenv("ENV", "dev")
    BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")

config = Config()
