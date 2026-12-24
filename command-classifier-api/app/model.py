"""
Loads the trained intent classifier and exposes a simple predict() function
with a confidence threshold + fallback intent for low-confidence predictions.
"""
import joblib
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__), "..", "models", "baseline_pipeline.joblib"
)
CONFIDENCE_THRESHOLD = 0.35
FALLBACK_INTENT = "unrecognized"

_pipeline = None


def _load_pipeline():
    global _pipeline
    if _pipeline is None:
        _pipeline = joblib.load(MODEL_PATH)
    return _pipeline


def predict_intent(text: str) -> dict:
    """
    Returns a dict: {intent, confidence, all_scores}
    Falls back to 'unrecognized' if confidence is below threshold, rather
    than forcing a possibly-wrong guess.
    """
    if not text or not text.strip():
        return {"intent": FALLBACK_INTENT, "confidence": 0.0, "all_scores": {}}

    pipeline = _load_pipeline()
    probs = pipeline.predict_proba([text])[0]
    classes = pipeline.classes_

    scored = sorted(zip(classes, probs), key=lambda x: x[1], reverse=True)
    top_intent, top_conf = scored[0]

    if top_conf < CONFIDENCE_THRESHOLD:
        intent = FALLBACK_INTENT
    else:
        intent = top_intent

    return {
        "intent": intent,
        "confidence": round(float(top_conf), 3),
        "all_scores": {k: round(float(v), 3) for k, v in scored[:5]},
    }
