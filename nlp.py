"""Preprocessing, intent classification, entity extraction and sentiment.
Uses only Python's standard library."""
import json
import math
import re
from collections import Counter
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "hr_data.json").read_text(encoding="utf-8"))
STOP = {"a", "an", "the", "is", "are", "am", "i", "me", "my", "do", "does", "what", "how",
        "when", "to", "of", "about", "be", "will", "get", "name"}
NEGATIVE = {"missing", "angry", "upset", "frustrated", "bad", "worst", "unhappy", "delay",
            "delayed", "problem", "wrong", "not"}


def stem(word):
    """Very simple stemmer: removes a plural 's'."""
    return word[:-1] if word.endswith("s") and len(word) > 3 else word


def preprocess(text):
    """Lowercase, tokenize, drop stop words and stem."""
    return [stem(t) for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]


def terms(text):
    words = preprocess(text)
    return words + [f"{a} {b}" for a, b in zip(words, words[1:])]


samples = [(p, name) for name, item in DATA.items() for p in item["patterns"]]
doc_freq = Counter(t for p, _ in samples for t in set(terms(p)))
idf = {t: math.log((1 + len(samples)) / (1 + n)) + 1 for t, n in doc_freq.items()}


def vectorize(text):
    """Turn text into a normalized TF-IDF vector."""
    vec = {t: n * idf[t] for t, n in Counter(terms(text)).items() if t in idf}
    length = math.sqrt(sum(v * v for v in vec.values())) or 1
    return {t: v / length for t, v in vec.items()}


vectors = [vectorize(p) for p, _ in samples]


def classify(text, threshold=0.3):
    """Return the intent with the highest cosine similarity, or None."""
    query = vectorize(text)
    scores = [sum(v * vec.get(t, 0) for t, v in query.items()) for vec in vectors]
    best = max(range(len(scores)), key=scores.__getitem__)
    return samples[best][1] if scores[best] >= threshold else None


def extract_entities(text):
    months = "jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec"
    dates = re.findall(rf"\b(?:\d{{1,2}}[/-]\d{{1,2}}[/-]\d{{2,4}}|\d{{1,2}}\s+(?:{months})[a-z]*|today|tomorrow)\b", text, re.I)
    name = re.search(r"\b(?:[Mm]y name is|I am|I'm)\s+([A-Z][a-z]+)", text)
    return {"dates": dates, "name": name.group(1) if name else None}


def is_negative(text):
    return bool(NEGATIVE & set(re.findall(r"[a-z]+", text.lower())))