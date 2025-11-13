"""
Train a sample fake resume detector.
Provide positive examples (fake) and negative (real) as text files or lists.
This is a minimal example that saves model to backend/models/fake_detector.pkl
"""
from pathlib import Path
from ..models.fake_detector import train_and_save

# sample training data (should be replaced with a real dataset)
real_samples = [
    "Experienced software engineer with Python, SQL, and data science projects.",
    "Data scientist with 5 years of experience, worked with TensorFlow and scikit-learn.",
    "Senior backend developer, microservices, AWS, Docker, Kubernetes."
]
fake_samples = [
    "Buy followers now!!! cheap service visit spamlink.com contact now.",
    "Best candidate ever guaranteed hire no interview apply now click here.",
    "Lorem ipsum dolor sit amet consectetur adipiscing elit repeated repeated repeated repeated."
]
X = real_samples + fake_samples
y = [0]*len(real_samples) + [1]*len(fake_samples)

if __name__ == "__main__":
    path = train_and_save(X, y)
    print("Saved model to", path)
