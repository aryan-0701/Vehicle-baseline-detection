import faiss
import numpy as np


class VectorDatabase:

    def __init__(self, dimension):

        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []

    def add_vectors(self, vectors, metadata):

        vectors = np.array(vectors).astype("float32")

        self.index.add(vectors)

        self.metadata.extend(metadata)

    def search(self, query_vector, k=10):

        query_vector = np.array([query_vector]).astype("float32")

        distances, indices = self.index.search(query_vector, k)

        results = []

        for i in indices[0]:

            results.append(self.metadata[i])

        return results