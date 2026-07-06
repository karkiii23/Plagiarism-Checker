class PairwiseReport:

    def generate(self, matches):

        report = []

        for match in matches:

            report.append({

                "Sentence in Document 1":

                    match["sentence1"],

                "Sentence in Document 2":

                    match["sentence2"],

                "Similarity":

                    f'{match["similarity"]}%'

            })

        return report