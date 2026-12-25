import os
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")

def run_query(sql):
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT","3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        consume_results=True,
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SET SESSION max_execution_time=5000")  # stop after 5 seconds
    cursor.execute(sql)
    rows = cursor.fetchmany(200)  # return at most 200 rows
    conn.close()
    return rows

if __name__ == "__main__":
    print(run_query("SELECT * FROM customers"))