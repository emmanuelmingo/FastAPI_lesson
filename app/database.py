import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

"""def dbconn(): # Not need since we already using sqlalchemy
    while True:
        try:
            conn = psycopg2.connect(host="localhost",database="fastapi", user="postgres", password="admin",cursor_factory=RealDictCursor)
            cursor = conn.cursor()
            print("Database connection was successful")
            break
        except Exception as error:
            print("Database failed to connect")
            print("Error:", error)
            time.sleep(2)"""

# corrected the URL scheme and added the missing '@' before the host
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL)

sessionLocal = sessionmaker(autocommit=False,autoflush=  False, bind=engine)

Base = declarative_base()

def get_db(): # Create a session for each reaquests and closes it when the request is done 
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()