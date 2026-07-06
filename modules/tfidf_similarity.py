from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd


class TFIDFSimilarity:

    def __init__(self):
        self.vectorizer = TfidfVectorizer()

    def compute(self, documents):

        tfidf_matrix = self.vectorizer.fit_transform(documents)

        similarity_matrix = cosine_similarity(tfidf_matrix)

        return similarity_matrix

    def dataframe(self, documents):

        matrix = self.compute(documents)

        return pd.DataFrame(
            matrix,
            index=[f"Doc {i+1}" for i in range(len(documents))],
            columns=[f"Doc {i+1}" for i in range(len(documents))]
        )