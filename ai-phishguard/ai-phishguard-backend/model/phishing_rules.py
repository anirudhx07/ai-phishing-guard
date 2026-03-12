import os
import joblib

BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(BASE_DIR, "phishing_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)
URL_MODEL_PATH = os.path.join(BASE_DIR, "url_model.pkl")
URL_VECTORIZER_PATH = os.path.join(BASE_DIR, "url_vectorizer.pkl")

url_model = joblib.load(URL_MODEL_PATH)
url_vectorizer = joblib.load(URL_VECTORIZER_PATH)

from urllib.parse import urlparse

# =============================
# Load ML model
# =============================
MODEL_PATH = os.path.join(os.path.dirname(__file__), "phishing_model.pkl")
# =============================
# Configuration
# =============================
URGENT_WORDS = ["urgent", "immediately", "asap", "now", "action required"]
ACTION_WORDS = ["verify", "login", "confirm", "reset", "update"]
SENSITIVE_WORDS = ["password", "otp", "account", "bank"]

BRANDS = ["paypal", "google", "amazon", "microsoft", "bank"]
SHORTENERS = ["bit.ly", "tinyurl", "t.co", "is.gd", "cutt.ly"]

# =============================
# Helper: Extract URLs
# =============================
URL_REGEX = r"(https?://[^\s]+)"

def extract_urls(text):
    return re.findall(URL_REGEX, text.lower())

# =============================
# Helper: Masked URL detection
# =============================
def is_masked_url(url):
    parsed = urlparse(url)
    domain = parsed.netloc

    # IP address instead of domain
    if re.match(r"\d+\.\d+\.\d+\.\d+", domain):
        return True

    # Too many hyphens or dots
    if domain.count("-") >= 2 or domain.count(".") >= 4:
        return True

    # Lookalike characters (paypaI vs paypal)
    if re.search(r"[a-z][0-9][a-z]", domain):
        return True

    return False

# =============================
# ML Prediction (Smoothed)
# =============================
def ml_predict(text: str) -> int:
    X = vectorizer.transform([text])
    prob = model.predict_proba(X)[0][1]
    return int(prob * 100)

# =============================
# MAIN ANALYSIS
# =============================
def analyze_text(text: str):
    text_lower = text.lower()
    urls = extract_urls(text)

    score = 0
    reasons = []
    features = []

    # -----------------------------
    # INTENT ANALYSIS
    # -----------------------------
    if any(w in text_lower for w in URGENT_WORDS):
        score += 15
        reasons.append("Urgency language detected")

    if any(w in text_lower for w in ACTION_WORDS):
        score += 15
        reasons.append("User action requested (login / verify)")

    if any(w in text_lower for w in SENSITIVE_WORDS):
        score += 20
        reasons.append("Sensitive information requested")

    # -----------------------------
    # URL ANALYSIS
    # -----------------------------
    if urls:
        score += 20
        reasons.append("Message contains external link")

        for url in urls:
            if any(s in url for s in SHORTENERS):
                score += 25
                reasons.append("Shortened URL hides destination")
                features.append("shortened-url")

            if is_masked_url(url):
                score += 30
                reasons.append("Masked or deceptive URL detected")
                features.append("masked-url")

            for brand in BRANDS:
                if brand in text_lower and brand not in url:
                    score += 25
                    reasons.append(f"Brand mismatch detected ({brand})")
                    features.append("brand-mismatch")

    # -----------------------------
    # CAPITAL PRESSURE
    # -----------------------------
    if text.isupper() and len(text) > 20:
        score += 10
        reasons.append("ALL CAPS used to pressure victim")

    # -----------------------------
    # ML SUPPORT
    # -----------------------------
    ml_score = ml_predict(text)

    # ML only influences if confident
    if ml_score >= 70:
        score += 15
        reasons.append("ML model strongly indicates phishing")

    score = min(score, 100)

    # -----------------------------
    # FINAL DECISION
    # -----------------------------
    verdict = "PHISHING" if score >= 60 else "SAFE"

    # Enforce clarity for demos
    if verdict == "PHISHING":
        score = max(score, 70)
    else:
        score = min(score, 40)

    return {
        "verdict": verdict,
        "risk_score": score,
        "ml_score": ml_score,
        "explanation": (
            "High-confidence phishing attempt detected using behavioral and URL analysis."
            if verdict == "PHISHING"
            else "Message appears safe with no strong phishing indicators."
        ),
        "detailed_reasons": reasons,
        "suspicious_features": features,
        "safety_tips": [
            "Avoid clicking suspicious links",
            "Verify sender identity independently",
            "Never share passwords or OTPs"
        ],
        "confidence": min(95, score + 5),
        "input_type": "URL" if urls else "Text"
    }
def apply_policy(score, signals, text):
    # 🚨 Credential harvesting = instant danger
    if any(s.code == "URL_CREDENTIAL_MASKING" for s in signals):
        return max(score, 80)

    # 🚨 OTP / Password request
    if "otp" in text.lower() or "password" in text.lower():
        return max(score, 75)

    # ML boost (optional)
    ml_score = ml_predict(text)
    return int(0.7 * score + 0.3 * ml_score)
def analyze_text(text: str):
    return {
        "verdict": "PHISHING" or "SAFE",
        "confidence": 85
    }