from sentence_transformers import SentenceTransformer


class EmbeddingEngine:

    def __init__(self):

        print("Loading embedding model...")

        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        print("Embedding model loaded")

    def encode(self, texts):

        return self.model.encode(texts)