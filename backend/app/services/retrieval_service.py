
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

# Configuration
COLLECTION_NAME = "institute_360"
MODEL_NAME = "all-MiniLM-L6-v2"

# Load embedding model once
print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)

# Create one shared Qdrant client
client = QdrantClient(path="./qdrant_data")


def retrieve_information(question: str, limit: int = 3):

    # Convert question into embedding
    question_embedding = model.encode(question).tolist()

    # Search Qdrant
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=question_embedding,
        limit=limit,
        with_payload=True
    )

    # Extract matching text
    retrieved_chunks = []

    for point in results.points:
        retrieved_chunks.append({
            "text": point.payload["text"],
            "score": point.score,
            "source": point.payload["source"]
        })

    return retrieved_chunks
