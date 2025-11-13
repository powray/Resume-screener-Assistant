import re
def clean_text(text):
    if not text:
        return ""
    t = text.replace("\r"," ").replace("\n"," ")
    t = re.sub(r"\s+"," ",t).strip()
    return t
