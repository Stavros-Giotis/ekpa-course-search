import os
import oracledb
from dotenv import load_dotenv

# Διαβάζει το .env και βάζει τις τιμές στο os.environ
load_dotenv()

# Σύνδεση στη βάση
conn = oracledb.connect(
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    dsn=os.environ["DB_DSN"],
)
print("connected")

# Curso fetches the results with sql from schemas
with conn.cursor() as cur:
    cur.execute("SELECT USER FROM dual")
    print("Χρήστης:", cur.fetchone()[0])

    #testing that the db supports vectors
    cur.execute("SELECT TO_VECTOR('[1, 2, 3]') FROM dual")
    print("Vector:", cur.fetchone()[0])

conn.close()