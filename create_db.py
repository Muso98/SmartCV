
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

load_dotenv()

# Connect to default 'postgres' database to create new db
try:
    con = psycopg2.connect(
        dbname='postgres',
        user=os.getenv('DB_USER', 'postgres'),
        host=os.getenv('DB_HOST', 'localhost'),
        password=os.getenv('DB_PASSWORD', 'postgres'),
        port=os.getenv('DB_PORT', '5432')
    )
    con.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cur = con.cursor()
    db_name = os.getenv('DB_NAME', 'smartcv_db')
    
    # Check if exists
    cur.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{db_name}'")
    exists = cur.fetchone()
    if not exists:
        cur.execute(f'CREATE DATABASE {db_name}')
        print(f"Database {db_name} created successfully.")
    else:
        print(f"Database {db_name} already exists.")
        
    cur.close()
    con.close()
except Exception as e:
    print(f"Error: {e}")
