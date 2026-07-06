from difflib import SequenceMatcher
import numpy as np


class SequenceSimilarity:

    def compute(self, documents):

        n = len(documents)

        similarity = np.zeros((n, n))

        for i in range(n):

            for j in range(n):

                score = SequenceMatcher(
                    None,
                    documents[i],
                    documents[j]
                ).ratio()

                similarity[i][j] = score

        return similarity