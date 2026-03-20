from qdrant_client import QdrantClient
import os
from qdrant_client.models import PointStruct, VectorParams, Distance

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "qdrant_data")

client = QdrantClient(path=DB_PATH)

COLLECTION_NAME = "documents"
def view_data():
    result = client.scroll(
        collection_name="documents",
        limit=10
    )
    return result

print(view_data())