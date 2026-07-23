import os
from pathlib import Path
from dotenv import load_dotenv


# Project root
BASE_DIR = Path(__file__).resolve().parents[2]


# Load .env
load_dotenv(BASE_DIR / ".env")


DATABASE_CONFIG = {

    "user": os.getenv("POSTGRES_USER"),

    "password": os.getenv("POSTGRES_PASSWORD"),

    "host": os.getenv("POSTGRES_HOST"),

    "port": os.getenv("POSTGRES_PORT"),

    "database": os.getenv("POSTGRES_DB")

}


DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DATABASE_CONFIG['user']}:"
    f"{DATABASE_CONFIG['password']}@"
    f"{DATABASE_CONFIG['host']}:"
    f"{DATABASE_CONFIG['port']}/"
    f"{DATABASE_CONFIG['database']}"
)


print("DATABASE CONNECT:")
print(DATABASE_URL.replace(
    DATABASE_CONFIG["password"],
    "******"
))