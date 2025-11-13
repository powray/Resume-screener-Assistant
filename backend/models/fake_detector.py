import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "fake_detector.pkl")

def train_and_save(X_texts, y_labels):
    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", max_features=5000)),
        ("clf", LogisticRegression(max_iter=1000))
    ])
    pipe.fit(X_texts, y_labels)
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(pipe, MODEL_PATH)
    return MODEL_PATH

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

def load_model_and_predict(text):
    model = load_model()
    if model is None:
        # default heuristic fallback
        from ..utils.fake_resume_detector import is_resume_likely_fake
        score, is_fake = is_resume_likely_fake(text)
        return score, is_fake
    pred_prob = model.predict_proba([text])[0][1]  # probability of class "1" as fake
    is_fake = pred_prob > 0.5
    return float(pred_prob), bool(is_fake)
