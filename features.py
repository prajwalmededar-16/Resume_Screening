# features.py
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib
import os

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")
os.makedirs(MODEL_DIR, exist_ok=True)
VECT_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")

def get_vectorizer(max_features=5000):
    """
    Load saved vectorizer if present else create a new one.
    """
    if os.path.exists(VECT_PATH):
        try:
            vec = joblib.load(VECT_PATH)
            return vec
        except Exception:
            pass
    vec = TfidfVectorizer(max_features=max_features, stop_words='english', ngram_range=(1,2), sublinear_tf=True)
    return vec

def save_vectorizer(vec):
    joblib.dump(vec, VECT_PATH)
