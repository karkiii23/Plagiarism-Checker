from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SBERTSimilarity:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def compute(self, documents):

        embeddings = self.model.encode(documents)

        similarity = cosine_similarity(embeddings)

        return similarity