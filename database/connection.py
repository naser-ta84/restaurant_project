import psycopg2
from psycopg2 import OperationalError
from dotenv import load_dotenv
import os

load_dotenv()  # بارگذاری متغیرهای محیطی از فایل .env

def get_connection():
    """
    Returns a PostgreSQL database connection.
    Uses environment variables for sensitive data.
    """
    try:
        connection = psycopg2.connect(
            dbname=os.getenv("DB_NAME", "restaurant_db"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432")
        )
        return connection
    except OperationalError as e:
        print(f"\n❌ Database connection error: {e}\n")
        return None
