from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Training data
texts = [
    "resume software engineer python java",
    "college assignment mathematics",
    "invoice payment bill amount",
    "meeting notes project discussion",
    "python java c programming code"
]

labels = [
    "Resume",
    "Assignment",
    "Invoice",
    "Notes",
    "Code"
]

# Create model
model = make_pipeline(CountVectorizer(), MultinomialNB())

# Train model
model.fit(texts, labels)

# Test
sample = ["python machine learning project resume"]
prediction = model.predict(sample)

print("Predicted Category:", prediction[0])