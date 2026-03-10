import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Job description
job_description = "Python machine learning data science NLP"

# Load resumes
data = pd.read_csv("resumes.csv")

# Combine job description with resumes
documents = [job_description] + data["Resume"].tolist()

# Convert text to numbers
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(documents)

# Compute similarity
scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

# Add scores
data["Score"] = scores

# Rank candidates
data = data.sort_values(by="Score", ascending=False)

print("\nCandidate Ranking:\n")
print(data)