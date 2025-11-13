import re
def is_resume_likely_fake(text):
    if not text:
        return (1.0, True)
    score = 0.0
    if len(text) < 300:
        score += 0.5
    if "http" in text or "www" in text:
        score += 0.3
    return (min(score,1.0), score>0.5)
