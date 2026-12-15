
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Load FAQ data
data = pd.read_csv("data/faqs.csv")

# Step 2: Extract customer questions
questions = data["question"]

# Step 3: Convert text into numerical values
vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(questions)

# Step 4: Display the result
print("Knowledge base loaded successfully!")

print("Total questions:", len(questions))

print("Question vectors shape:", question_vectors.shape)
