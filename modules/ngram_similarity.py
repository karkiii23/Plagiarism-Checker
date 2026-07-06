from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class NGramSimilarity:

    def __init__(self, n=2):
        self.n = n

    def compute(self, documents):

        vectorizer = CountVectorizer(
            analyzer="word",
            ngram_range=(self.n, self.n)
        )

        matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(matrix)

        return similarity