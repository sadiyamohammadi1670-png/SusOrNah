import os
from functools import lru_cache

import joblib
import pytesseract
import requests
from PIL import Image


@lru_cache
def scorer():
    """Use MuRIL if trained, otherwise the baseline."""
    if os.path.isdir("muril-fake-news"):
        from transformers import pipeline
        clf = pipeline("text-classification", model="muril-fake-news", top_k=None)

        def score(text):
            out = clf([text], truncation=True, max_length=128)[0]
            return {s["label"]: s["score"] for s in out}["LABEL_1"]
    else:
        model = joblib.load("baseline.joblib")

        def score(text):
            return float(model.predict_proba([text])[0][1])
    return score


def fact_checks(text):
    key = os.getenv("FACTCHECK_KEY")
    if not key:
        return []
    try:
        r = requests.get(
            "https://factchecktools.googleapis.com/v1alpha1/claims:search",
            params={"query": text[:200], "key": key, "pageSize": 3}, timeout=10)
        r.raise_for_status()
    except requests.RequestException:
        return []
    return [f"{v.get('publisher', {}).get('name')}: {v.get('textualRating')} {v.get('url')}"
            for c in r.json().get("claims", []) for v in c.get("claimReview", [])]


def analyse(text):
    if not text or len(text.strip()) < 15:
        return "Not enough text to check."
    p = scorer()(text)
    verdict = ("Looks suspicious" if p > 0.75
               else "Unsure" if p > 0.35 else "No strong warning signs")
    found = "\n".join(fact_checks(text)) or "No published fact-check found."
    return (f"{verdict} (fake score {p:.2f})\n\n"
            f"Related fact-checks (confirm they match the claim):\n{found}")


def from_image(path):
    return pytesseract.image_to_string(Image.open(path), lang="eng+hin")


@lru_cache
def whisper():
    from faster_whisper import WhisperModel
    return WhisperModel("small", compute_type="int8")


def from_media(path):
    segments, _ = whisper().transcribe(path)
    return " ".join(s.text for s in segments)
