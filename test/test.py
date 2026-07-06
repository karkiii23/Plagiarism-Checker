from  modules.sbert_similarity import SBERTSimilarity

# Sample documents
documents = [
    "Machine learning is a branch of artificial intelligence.",
    "Artificial intelligence includes machine learning.",
    "I like playing cricket on weekends.",
    "Deep learning is a subset of machine learning."
]

# Create object
sbert = SBERTSimilarity()

# Compute similarity matrix
similarity_matrix = sbert.compute(documents)

# Print matrix
print("Similarity Matrix:\n")
print(similarity_matrix)