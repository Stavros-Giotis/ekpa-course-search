from pathlib import Path
from db import get_connection

#python skips the ; at the end of the cmd
sql = Path("sql/schema.sql").read_text(encoding="utf-8").strip().rstrip(";")

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(sql)

print("the courses board is ready")