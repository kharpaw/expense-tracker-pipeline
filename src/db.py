import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()

def connecting():
    try:
        conn = psycopg2.connect(
        dbname=os.getenv("dbname"),
        user=os.getenv("user"),
        password=os.getenv("password"),
        host=os.getenv("host"),
        port=os.getenv("port")
        )
        return conn
    except Exception as e:
        print(e)

connecting()