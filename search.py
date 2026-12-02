import argparse
import array

from db import get_connection
from embeddings import embed


def search(query, k=5, min_semester=None):
    """Βρίσκει τα k μαθήματα με το πιο κοντινό νόημα στην ερώτηση."""
    #making the question a vector
    q = array.array("f", embed([query])[0].tolist())

    params = {"q": q, "k": k}
    where = ""
    if min_semester is not None:
        #Hybrid search:  SQL filter + semantic classification within the same query
        where = "WHERE semester >= :min_sem"
        params["min_sem"] = min_semester

    sql = f"""
        SELECT code, title, semester,
               VECTOR_DISTANCE(embedding, :q, COSINE) AS distance
        FROM courses
        {where}
        ORDER BY distance
        FETCH FIRST :k ROWS ONLY
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Σημασιολογική αναζήτηση μαθημάτων ΕΚΠΑ")
    parser.add_argument("query", nargs="?",help="τι ψάχνεις, σε φυσική γλώσσα")
    parser.add_argument("-k", type=int, default=5, help="πόσα αποτελέσματα (default 5)")
    parser.add_argument("--min-semester", type=int, help="μόνο μαθήματα από αυτό το εξάμηνο και μετά")
    args = parser.parse_args()

    def show(query):
        results = search(query, args.k, args.min_semester)
        print(f'\n🔎 "{query}"\n')
        for code, title, semester, distance in results:
            print(f"  {1 - distance:.2f}  [{semester}ο εξ.]  {code:<7} {title}")
        print()

    if args.query:
        show(args.query)
    else:
        # loads once the model runs faster after that first run
        print("Γράψε την ερώτησή σου (κενό Enter για έξοδο)")
        while True:
            try:
                query = input("> ").strip()
            except (EOFError, KeyboardInterrupt):   # Ctrl+D / Ctrl+C clears output(wont throw a traceback)
                print()
                break
            if not query:
                break
            show(query)