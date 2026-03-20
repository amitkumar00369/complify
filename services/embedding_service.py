from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en")

def generate_embeddings(chunks):
    return model.encode(chunks)