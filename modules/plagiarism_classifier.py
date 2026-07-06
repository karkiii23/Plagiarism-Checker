class PlagiarismClassifier:

    def __init__(self):

        self.thresholds = {

            "No Plagiarism": 20,

            "Low Plagiarism": 40,

            "Medium Plagiarism": 70,

            "High Plagiarism": 100

        }

    def classify(self, score):

        percentage = score * 100

        if percentage < 20:
            return "No Plagiarism"

        elif percentage < 40:
            return "Low Plagiarism"

        elif percentage < 70:
            return "Medium Plagiarism"

        else:
            return "High Plagiarism"