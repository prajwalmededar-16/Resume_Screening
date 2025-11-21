# preprocessing.py
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import spacy

def safe_nltk_setup():
    """
    Ensure required NLTK and spaCy models are downloaded when the app starts.
    """
    try:
        nltk.data.find('tokenizers/punkt')
    except Exception:
        nltk.download('punkt')
    try:
        nltk.data.find('corpora/stopwords')
    except Exception:
        nltk.download('stopwords')
    try:
        nltk.data.find('corpora/wordnet')
    except Exception:
        nltk.download('wordnet')
    # spacy model
    try:
        spacy.load("en_core_web_sm")
    except Exception:
        import subprocess, sys
        subprocess.run([sys.executable, "-m", "spacy", "download", "en_core_web_sm"], check=False)

# Preprocess function
lemmatizer = WordNetLemmatizer()
_stopwords = set(stopwords.words('english'))

def preprocess_text(text):
    if not text:
        return ""
    # normalize
    text = text.lower()
    # remove emails, urls, and phone numbers (keep words)
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'http\S+|www\.\S+', ' ', text)
    text = re.sub(r'\+?\d[\d\s\-\(\)]{6,}\d', ' ', text)
    # remove non-alphabetic characters but keep spaces
    text = re.sub(r'[^a-z\s]', ' ', text)
    # collapse spaces
    text = re.sub(r'\s+', ' ', text).strip()
    # tokenize & remove stopwords and lemmatize
    tokens = [lemmatizer.lemmatize(tok) for tok in text.split() if tok not in _stopwords and len(tok) > 1]
    return " ".join(tokens)
