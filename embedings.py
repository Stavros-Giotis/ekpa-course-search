from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# downloads the model only the first itme ts runs(500mbs)
model = SentenceTransformer(MODEL_NAME)


def embed(texts):
    """takes a list of texts and returns a vector (384 numbers) for each one"""
    return model.encode(texts, normalize_embeddings=True)