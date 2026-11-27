
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import uuid
import os

# File location
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

FILE_PATH = os.path.join(BASE_DIR, "college_knowledge.txt")

# Configuration
COLLECTION_NAME = "institute_360"
MODEL_NAME = "all-MiniLM-L6-v2"

# Load embedding model
print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)

# Connect to Qdrant
client = QdrantClient(path="./qdrant_data")


def split_into_chunks(text):
    # Split document using blank lines
    chunks = [
        chunk.strip()
        for chunk in text.split("\n\n")
        if chunk.strip()
    ]

    return chunks


def ingest_documents():

    if not os.path.exists(FILE_PATH):
        print("College knowledge file not found!")
        return

    # Read document
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        text = file.read()

    print("Document loaded successfully!")

    # Split into chunks
    chunks = split_into_chunks(text)

    print("Total chunks:", len(chunks))

    points = []

    for index, chunk in enumerate(chunks):

        # Generate embedding
        embedding = model.encode(chunk).tolist()

        # Stable ID prevents duplicate records on reruns
        point_id = str(
            uuid.uuid5(
                uuid.NAMESPACE_URL,
                f"institute_360:{index}:{chunk}"
            )
        )

        point = PointStruct(
            id=point_id,
            vector=embedding,
            payload={
                "text": chunk,
                "source": "college_knowledge.txt",
                "chunk_index": index
            }
        )

        points.append(point)

    # Store vectors in Qdrant
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    print("Documents stored successfully in Qdrant!")
    print("Total vectors stored:", len(points))


if __name__ == "__main__":
    try:
        ingest_documents()
    finally:
        client.close()
