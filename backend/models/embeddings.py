from sentence_transformers import SentenceTransformer
import os

def get_model(model_name=None):
    model_name = model_name or os.getenv("SENTENCE_TRANSFORMER_MODEL", "all-MiniLM-L6-v2")
    return SentenceTransformer(model_name)

def embed_texts(texts, model):
    return model.encode(texts, convert_to_tensor=False, show_progress_bar=False)
