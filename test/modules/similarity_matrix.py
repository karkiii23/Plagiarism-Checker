import pandas as pd


class SimilarityMatrix:

    def create(self, matrix):

        rows = len(matrix)

        return pd.DataFrame(

            matrix,

            index=[

                f"Doc {i+1}"

                for i in range(rows)

            ],

            columns=[

                f"Doc {i+1}"

                for i in range(rows)

            ]

        )

    def percentage(self, matrix):

        return (matrix * 100).round(2)