from functools import wraps
import psycopg2
from psycopg2 import DatabaseError, OperationalError

def safe_int(prompt, allow_zero=False):
    while True:
        try:
            value = int(input(prompt))
            if value == 0 and not allow_zero:
                raise ValueError
            return value
        except ValueError:
            print("❌ Please enter a valid integer.")

def safe_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Please enter a valid number.")

from psycopg2 import DatabaseError, OperationalError

def safe_service(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, TypeError):
            print("❌ Invalid input!")
        except (DatabaseError, OperationalError):
            print("❌ Database error occurred.")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
    return wrapper


def safe_db_query(func):
    """
    Decorator for safely executing database queries.
    Catches OperationalError and DatabaseError.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (OperationalError, DatabaseError) as e:
            print(f"❌ Database error: {e}")
            return None
    return wrapper