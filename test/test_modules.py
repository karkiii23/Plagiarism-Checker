import os

from modules.preprocessing import TextPreprocessor
from modules.tfidf_similarity import TFIDFSimilarity
from modules.ngram_similarity import NGramSimilarity
from modules.sequence_similarity import SequenceSimilarity
from modules.sbert_similarity import SBERTSimilarity
from modules.weighted_similarity import WeightedSimilarity
from modules.sentence_matcher import SentenceMatcher
from modules.visualization import Visualization
from modules.pdf_report import PDFReport


documents = [

"""
Python is one of the most popular programming languages.
Machine learning uses Python extensively.
Artificial Intelligence is growing rapidly.
""",

"""
Python is one of the most popular programming languages.
Machine learning is becoming increasingly popular.
Artificial Intelligence is growing rapidly.
""",

"""
Java is an object oriented programming language.
Database systems use SQL.
Networking is an important subject.
"""

]

#######################################################
# NLP Preprocessing
#######################################################

print("=" * 60)
print("PREPROCESSING")
print("=" * 60)

preprocessor = TextPreprocessor()

clean_documents = []

for doc in documents:

    result = preprocessor.preprocess(doc)

    clean_documents.append(result["clean_text"])

print(clean_documents)


#######################################################
# TF-IDF
#######################################################

print("\n")
print("=" * 60)
print("TF-IDF")
print("=" * 60)

tfidf = TFIDFSimilarity()

tfidf_matrix = tfidf.compute(clean_documents)

print(tfidf_matrix)


#######################################################
# N-Gram
#######################################################

print("\n")
print("=" * 60)
print("NGRAM")
print("=" * 60)

ngram = NGramSimilarity(2)

ngram_matrix = ngram.compute(clean_documents)

print(ngram_matrix)


#######################################################
# Sequence Matcher
#######################################################

print("\n")
print("=" * 60)
print("SEQUENCE")
print("=" * 60)

sequence = SequenceSimilarity()

sequence_matrix = sequence.compute(clean_documents)

print(sequence_matrix)


#######################################################
# SBERT
#######################################################

print("\n")
print("=" * 60)
print("SBERT")
print("=" * 60)

sbert = SBERTSimilarity()

sbert_matrix = sbert.compute(clean_documents)

print(sbert_matrix)


#######################################################
# Weighted Similarity
#######################################################

print("\n")
print("=" * 60)
print("WEIGHTED")
print("=" * 60)

weighted = WeightedSimilarity()

final_similarity = weighted.calculate(

    tfidf_matrix,

    ngram_matrix,

    sequence_matrix,

    sbert_matrix

)

print(final_similarity)


#######################################################
# Sentence Matcher
#######################################################

print("\n")
print("=" * 60)
print("SENTENCE MATCHES")
print("=" * 60)

matcher = SentenceMatcher()

matches = matcher.compare(

    documents[0],

    documents[1]

)

for match in matches:

    print(match)


#######################################################
# Visualization
#######################################################

print("\n")
print("=" * 60)
print("VISUALIZATION")
print("=" * 60)

visual = Visualization()

filenames = [

"Doc1",

"Doc2",

"Doc3"

]

heatmap = visual.heatmap(

    final_similarity,

    filenames

)

print("Heatmap Saved:", heatmap)

pair_labels = [

"Doc1-Doc2",

"Doc1-Doc3",

"Doc2-Doc3"

]

pair_scores = [

final_similarity[0][1] * 100,

final_similarity[0][2] * 100,

final_similarity[1][2] * 100

]

chart = visual.similarity_chart(

    pair_labels,

    pair_scores

)

print("Bar Chart Saved:", chart)

table = visual.similarity_table(

    final_similarity,

    filenames

)

print(table)


#######################################################
# PDF Report
#######################################################

print("\n")
print("=" * 60)
print("PDF REPORT")
print("=" * 60)

pdf = PDFReport()

pdf.generate(

    table,

    heatmap

)

print("PDF Generated Successfully")

print("\n")
print("=" * 60)
print("ALL MODULES WORKING SUCCESSFULLY")
print("=" * 60)