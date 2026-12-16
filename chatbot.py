import pandas as pd
import re
import nltk

from pathlib import Path
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Step 1: Download stopwords
nltk.download("stopwords", quiet=True)

# Step 2: Initialize preprocessing tools
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()

# Step 3: Find project folder
BASE_DIR = Path(__file__).resolve().parent

# Step 4: Load FAQ dataset
data = pd.read_csv(BASE_DIR / "data" / "faqs.csv")
questions = data["question"]


# Step 5: Text preprocessing
def preprocess_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Split text into words
    words = text.split()

    # Remove stopwords and apply stemming
    processed_words = [
        stemmer.stem(word)
        for word in words
        if word not in stop_words
    ]

    # Join words
    return " ".join(processed_words)


# Step 6: Preprocess FAQ questions
processed_questions = questions.apply(preprocess_text)

# Step 7: Create TF-IDF model
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(processed_questions)


# Step 8: Generate chatbot response


def get_response(user_question):

    if not user_question.strip():
        return "Please enter a question."

    # Handle greetings
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]

    if user_question.lower().strip() in greetings:
        return "Hello! Welcome to AI Customer Support. How can I help you?"

    # Preprocess user question
    processed_question = preprocess_text(user_question)

    # Convert question into TF-IDF vector
    user_vector = vectorizer.transform([processed_question])

    # Calculate similarity
    similarity = cosine_similarity(user_vector, question_vectors)

    # Find best matching FAQ
    best_match = similarity.argmax()
    score = similarity[0][best_match]

    # Handle unknown questions with suggestions
    if score < 0.20:

        top_matches = similarity[0].argsort()[::-1][:3]

        suggestions = [
            questions.iloc[index]
            for index in top_matches
        ]

        return (
            "Sorry, I couldn't understand your question.\n"
            "Here are some questions you can try:\n"
            + "\n".join("- " + question for question in suggestions)
        )

    return data.iloc[best_match]["answer"]

   
           