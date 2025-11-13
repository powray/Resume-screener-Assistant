import numpy as np
def compute_cosine_similarity(a,b):
    va = np.array(a); vb = np.array(b)
    denom = (np.linalg.norm(va) * np.linalg.norm(vb))
    if denom == 0:
        return 0.0
    return float((va @ vb) / denom)
