# Make sure to do this first in your virtual env
# pip install psycopg2

from sqlalchemy import create_engine

POSTGRESQL_DB_URL = "postgresql://username:password@localhost:5432/dbname"
