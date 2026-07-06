from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import nltk

nltk.download("punkt", quiet=True)


class SentenceMatcher:

    def __init__(self, threshold=0.80):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.threshold = threshold

    def compare(self, doc1, doc2):

        sentences1 = nltk.sent_tokenize(doc1)

        sentences2 = nltk.sent_tokenize(doc2)

        embeddings1 = self.model.encode(sentences1)

        embeddings2 = self.model.encode(sentences2)

        similarity = cosine_similarity(
            embeddings1,
            embeddings2
        )

        matches = []

        for i in range(len(sentences1)):

            for j in range(len(sentences2)):

                score = similarity[i][j]

                if score >= self.threshold:

                    matches.append({

                        "doc1_index": i + 1,

                        "doc2_index": j + 1,

                        "sentence1": sentences1[i],

                        "sentence2": sentences2[j],

                        "similarity": round(score * 100, 2)

                    })

        return matches