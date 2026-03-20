

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "qdrant_data")

client = QdrantClient(path=DB_PATH)


COLLECTION_NAME = "documents"

from qdrant_client.models import VectorParams, Distance

def create_collection():
    collections = client.get_collections().collections
    names = [c.name for c in collections]
    print("names ..............................",names)

    if COLLECTION_NAME not in names:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=384,  # embedding size
                distance=Distance.COSINE
            )
        )
# def create_collection():
#     client.recreate_collection(
#         collection_name=COLLECTION_NAME,
#         vectors_config=VectorParams(size=384, distance=Distance.COSINE)
#     )

def store_vectors(chunks, embeddings):
    create_collection()  # 🔥 ADD THIS LINE

    points = []

    for i, (text, vector) in enumerate(zip(chunks, embeddings)):
        points.append(
            PointStruct(
                id=i,
                vector=vector.tolist(),
                payload={"text": text}
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )
    
def search(vector):
    print("vector .............................", vector)
    if isinstance(vector, list) and isinstance(vector[0], list):
            vector = vector[0]

    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=3
    )
    print("result .............", results)

    return [r.payload["text"] for r in results]