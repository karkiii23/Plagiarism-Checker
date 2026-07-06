import numpy as np


class WeightedSimilarity:

    def __init__(
        self,
        tfidf_weight=0.40,
        ngram_weight=0.20,
        sequence_weight=0.15,
        sbert_weight=0.25
    ):

        total = (
            tfidf_weight +
            ngram_weight +
            sequence_weight +
            sbert_weight
        )

        if round(total, 2) != 1.00:
            raise ValueError(
                "Weights must add up to 1.0"
            )

        self.tfidf_weight = tfidf_weight
        self.ngram_weight = ngram_weight
        self.sequence_weight = sequence_weight
        self.sbert_weight = sbert_weight

    def calculate(
        self,
        tfidf_matrix,
        ngram_matrix,
        sequence_matrix,
        sbert_matrix
    ):

        final = (

            tfidf_matrix * self.tfidf_weight +

            ngram_matrix * self.ngram_weight +

            sequence_matrix * self.sequence_weight +

            sbert_matrix * self.sbert_weight

        )

        return np.round(final, 4)