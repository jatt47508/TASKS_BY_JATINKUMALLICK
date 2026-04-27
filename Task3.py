from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("=== Movie Recommendation System (Indian) ===")
print("Type a movie name (or 'exit' to stop)\n")
movies = [
    "3 Idiots comedy drama education",
    "Taare Zameen Par emotional drama school",
    "Dangal sports wrestling biography",
    "Chak De India sports hockey patriotism",
    "Kabir Singh romance drama",
    "Dilwale Dulhania Le Jayenge romance classic",
    "Krrish superhero action sci-fi",
    "Ra.One superhero action sci-fi",
    "Bhool Bhulaiyaa horror comedy",
    "Stree horror comedy",
    "Drishyam thriller crime",
    "Andhadhun thriller mystery"
]
vectorizer = CountVectorizer()
matrix = vectorizer.fit_transform(movies)
similarity = cosine_similarity(matrix)

while True:
    user_input = input("You: ").lower()
    if user_input == "exit":
        print("Goodbye!")
        break
    found = False
    for i in range(len(movies)):
        if user_input in movies[i].lower():
            found = True
            print("\nRecommended movies:")
            scores = list(enumerate(similarity[i]))
            scores = sorted(scores, key=lambda x: x[1], reverse=True)
            for j in scores[1:3]:
                print("-", movies[j[0]].title())

            print()
            break
    if not found:
        print("Movie not found in dataset\n")
