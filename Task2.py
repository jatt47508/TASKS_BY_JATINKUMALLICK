#TASK 2: Spam Detection code
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
print("=== Spam Message Detector ===")
print("Type 'exit' to stop\n")
messages = [
    "Win money now",
    "Claim your prize",
    "Hello friend how are you",
    "Let's meet tomorrow",
    "Free gift offer",
    "Call me when free"
]
labels = ["spam", "spam", "not spam", "not spam", "spam", "not spam"]
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Exiting... Goodbye!")
        break

    user_data = vectorizer.transform([user_input])
    result = model.predict(user_data)

    print("Bot:", result[0])
    print()  
