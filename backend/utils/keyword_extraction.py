from sklearn.feature_extraction.text import TfidfVectorizer
import re
def extract_keywords(text, top_k=10):
    text = re.sub(r"[^a-zA-Z0-9\s]"," ", text).lower()
    try:
        vect = TfidfVectorizer(stop_words="english", max_features=top_k)
        X = vect.fit_transform([text])
        return list(vect.get_feature_names_out())[:top_k]
    except:
        tokens = [t for t in text.split() if len(t)>3]
        return tokens[:top_k]
