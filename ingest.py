import array
import json
from pathlib import Path

from db import get_connection
from embeddings import embed

#read courses from JSON
courses = json.loads(Path("data/courses.json").read_text(encoding="utf-8"))
print(f"Διάβασα {len(courses)} μαθήματα")

#make the vectors. GIve it a title and a description
texts = [f"{c['title']}. {c['description']}" for c in courses]
vectors = embed(texts)
print(f"Έφτιαξα {len(vectors)} vectors")

#Make the lines read for the DB
rows = [
    (c["code"], c["title"], c["semester"], c["description"], array.array("f", v.tolist()))
    for c, v in zip(courses, vectors)
]

#Insert to the DB
with get_connection() as conn:
    with conn.cursor() as cur:
        # Delete the old ones so it can change whever we change the JSON
        cur.execute("DELETE FROM courses")
        cur.executemany(
            """
            INSERT INTO courses (code, title, semester, description, embedding)
            VALUES (:1, :2, :3, :4, :5)
            """,
            rows,
        )
    conn.commit() 

print(f"Αποθηκεύτηκαν {len(rows)} μαθήματα στη βάση")