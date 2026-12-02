import os
import oracledb
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """returns a new sign in to the db with credentials from the .env"""
    return oracledb.connect(
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        dsn=os.environ["DB_DSN"],
    )