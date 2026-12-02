# ekpa-course-search

Semantic search over the undergraduate courses of the Department of Informatics & Telecommunications (NKUA / ΕΚΠΑ), powered by **Oracle AI Database 26ai** and **AI Vector Search**.

Ask in natural language, in Greek or English, and get the most relevant courses ranked by meaning rather than by keyword matching.

```
$ python search.py "neural networks and deep learning"
  0.69  [7ο εξ.]  ΕΠ22στ  Ειδικά Θέματα Επικοινωνιών και Επεξεργασίας Σήματος: Βαθιά Μάθηση
  0.58  [8ο εξ.]  ΘΠ23    Υπολογιστική Θεωρία Μηχανικής Μάθησης
  0.57  [6ο εξ.]  ΘΠ16β   Αλγόριθμοι-Θεμελιώσεις Μηχανικής Μάθησης
  0.54  [6ο εξ.]  ΕΠ08    Αναγνώριση Προτύπων–Μηχανική Μάθηση
  0.53  [8ο εξ.]  ΥΣ24    Σχεδίαση & Χρήση Περιβαλλόντων η-Μάθησης
```

## How it works

```
courses.json ──► embedding model ──► Oracle VECTOR column
                                            │
query ──────────► embedding model ──► VECTOR_DISTANCE (cosine) ──► top-k courses
```

1. Each course (title + description) is turned into a 384-dimensional vector with a multilingual sentence-transformers model (`paraphrase-multilingual-MiniLM-L12-v2`).
2. The vectors are stored in Oracle in a native `VECTOR(384, FLOAT32)` column, next to the regular relational data.
3. A query is embedded the same way, and courses are ranked with `VECTOR_DISTANCE(..., COSINE)`.
4. **Hybrid search:** semantic ranking and relational filters (e.g. `WHERE semester >= 5`) run in the same SQL query, in the same database. No separate vector store is needed.

Because the model is multilingual, an English query finds the right courses even though the course data is in Greek.

## Tech stack

- Oracle AI Database 26ai Free (Docker)
- Python with `python-oracledb` in thin mode (no Oracle Client needed)
- `sentence-transformers` (runs on CPU)

## Quick start

Requirements: Docker and Python 3.10+.

```bash
# 1. Configure
cp .env.example .env           # then set your own passwords

# 2. Start the database (the first start takes a few minutes)
docker compose up -d
docker logs -f oracle-free     # wait for "DATABASE IS READY TO USE!", then Ctrl+C

# 3. Create the application user
bash scripts/create_user.sh

# 4. Python environment
python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt

# 5. Create the table and load the courses
python setup_db.py
python ingest.py

# 6. Search
python search.py "θέλω κάτι με δίκτυα και ασφάλεια"
python search.py "build my own CPU" --min-semester 5
python search.py               # interactive mode: the model loads once, then queries are instant
```

### Options

| Option | Description |
|---|---|
| `query` | What you are looking for, in natural language. Omit it for interactive mode. |
| `-k N` | Number of results (default 5). |
| `--min-semester N` | Only courses from semester N onwards (hybrid search). |

## Project structure

```
├── data/courses.json        # 105 courses: code, title, semester, type, ECTS, URL, description
├── sql/schema.sql           # courses table with a VECTOR column
├── scripts/create_user.sh   # creates the database user from .env
├── docker-compose.yml       # Oracle AI Database 26ai Free container
├── db.py                    # database connection
├── embeddings.py            # embedding model wrapper
├── check_db.py              # connection and VECTOR support check
├── setup_db.py              # creates the schema
├── ingest.py                # embeds the courses and loads them into Oracle
└── search.py                # semantic + hybrid search CLI
```

## Data

The course list comes from the [department's course catalog](https://di.uoa.gr/studies/undergraduate/courses). The descriptions are short summaries written for this project based on each course page, not the official text.

## Next steps

- Generate embeddings inside the database with an ONNX model (`DBMS_VECTOR.LOAD_ONNX_MODEL` + `VECTOR_EMBEDDING`)
- Add an HNSW or IVF vector index for larger datasets
- A small web UI