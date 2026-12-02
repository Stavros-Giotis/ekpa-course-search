from sentence_transformers import util
from embeddings import embed

sentences = [
    "Αλγόριθμοι και δομές δεδομένων",
    "Ταξινόμηση, γράφοι και δέντρα αναζήτησης",
    "Ιστορία της αρχαίας Ελλάδας",
]

vectors = embed(sentences)
print("Σχήμα:", vectors.shape)   # (3, 384) = 3 sentences × 384 numbers
print("Πρώτοι 5 αριθμοί:", vectors[0][:5])

print("Ομοιότητα 1↔2:", float(util.cos_sim(vectors[0], vectors[1])))
print("Ομοιότητα 1↔3:", float(util.cos_sim(vectors[0], vectors[2])))