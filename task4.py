from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("=== AI Resume Screening System ===\n")

job_description = input("Enter job description: ").lower()

resumes = [
    "python machine learning data science projects",
    "marketing sales communication skills",
    "java developer backend spring boot",
    "python data analysis pandas numpy"
]

vectorizer = CountVectorizer()
all_text = [job_description] + resumes
matrix = vectorizer.fit_transform(all_text)
similarity = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

print("\n--- Matching Results ---\n")

for i, score in enumerate(similarity):
    print(f"Resume {i+1} match score: {round(score, 2)}")
best_match = similarity.argmax()
print(f"\nBest candidate: Resume {best_match + 1}")
