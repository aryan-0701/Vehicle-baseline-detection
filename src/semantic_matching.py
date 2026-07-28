import pandas as pd

from src.embedding_engine import EmbeddingEngine
from src.spec_text_generator import generate_vehicle_text
from src.vector_database import VectorDatabase


def build_vehicle_vector_db(vehicle_specs):

    embedder = EmbeddingEngine()

    texts = []
    metadata = []

    for _, row in vehicle_specs.iterrows():

        text = generate_vehicle_text(row)

        texts.append(text)

        metadata.append({
            "make": row["make"],
            "model": row["model"],
            "year": row["year"]
        })

    embeddings = embedder.encode(texts)

    db = VectorDatabase(len(embeddings[0]))

    db.add_vectors(embeddings, metadata)

    return db, embedder


def search_similar_vehicles(requirements, db, embedder):

    query_text = " ".join(requirements)

    query_embedding = embedder.encode([query_text])[0]

    results = db.search(query_embedding, k=10)

    return results