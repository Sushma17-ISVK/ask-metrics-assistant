"""Find the best-matching KPI definition for a plain-English question."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Invented definitions for a fictional subscription app
METRICS = {
    "Churn rate": "Share of subscribers who cancel during a month.",
    "Activation rate": "Share of new signups who finish setup within seven days.",
    "Monthly active users": "Unique users who open the app at least once in 30 days.",
    "Average revenue per user": "Monthly revenue divided by monthly active users.",
    "False positive rate": "Share of legitimate transactions wrongly flagged as fraud.",
}


def ask(question, threshold=0.15):
    names = list(METRICS)
    docs = [f"{name} {name} {METRICS[name]}" for name in names]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(docs)
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    best = scores.argmax()
    if scores[best] < threshold:
        return "Sorry, I couldn't find a matching definition."
    return f"{names[best]}: {METRICS[names[best]]}"


if __name__ == "__main__":
    print("Ask about a metric (type 'quit' to exit).")
    while (q := input("\n> ").strip()).lower() != "quit":
        print(ask(q))
